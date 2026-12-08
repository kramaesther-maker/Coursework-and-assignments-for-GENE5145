
#!/usr/bin/env python3

"""
Manhattan and QQ Plot Assignment
Author: Esther Krama
Dataset: Pan-UK Biobank, Ischemic Heart Disease (411)
Population: European ancestry (EUR)
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from scipy.special import ndtri_exp
from scipy.stats import chi2
from colorspacious import cspace_convert


# --------------------------------------------------
# 1. Command-line arguments
# --------------------------------------------------

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Generate GWAS Manhattan and QQ plots."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Input GWAS summary statistics file"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Output PDF filename"
    )

    parser.add_argument(
        "--threshold",
        type=float,
        default=5e-8,
        help="Genome-wide significance threshold"
    )

    args = parser.parse_args()

    if not 0 < args.threshold < 1:
        parser.error("Threshold must be between 0 and 1.")

    if Path(args.output).suffix.lower() != ".pdf":
        parser.error("Output filename must end in .pdf.")

    return args


# --------------------------------------------------
# 2. Read and filter GWAS summary statistics
# --------------------------------------------------

def load_gwas(filename):

    columns = [
        "chr",
        "pos",
        "neglog10_pval_EUR",
        "low_confidence_EUR"
    ]

    compression = (
        "gzip" if str(filename).endswith((".gz", ".bgz"))
        else None
    )

    filtered_chunks = []
    total_variants = 0

    reader = pd.read_csv(
        filename,
        sep="\t",
        compression=compression,
        usecols=columns,
        dtype={"chr": str, "low_confidence_EUR": str},
        chunksize=500000
    )

    for chunk in reader:

        total_variants += len(chunk)

        chromosome = pd.to_numeric(
            chunk["chr"], errors="coerce"
        )

        position = pd.to_numeric(
            chunk["pos"], errors="coerce"
        )

        pvalues = pd.to_numeric(
            chunk["neglog10_pval_EUR"],
            errors="coerce"
        )

        confidence = (
            chunk["low_confidence_EUR"]
            .str.strip()
            .str.lower()
        )

        # Retain valid, high-confidence autosomal variants.
        valid = (
            chromosome.isin(range(1, 23))
            & np.isfinite(position)
            & (position > 0)
            & np.isfinite(pvalues)
            & (pvalues >= 0)
            & (confidence == "false")
        ).fillna(False)

        clean = pd.DataFrame({
            "chr": chromosome[valid].astype("int8"),
            "pos": position[valid].astype("int64"),
            "neglog10_p": pvalues[valid].astype("float64")
        })

        filtered_chunks.append(clean)

        print(
            f"Processed {total_variants:,} variants",
            flush=True
        )

    if not filtered_chunks:
        raise ValueError("No GWAS records found.")

    data = pd.concat(
        filtered_chunks,
        ignore_index=True
    )

    if data.empty:
        raise ValueError("No variants passed filtering.")

    data = data.sort_values(
        ["chr", "pos"]
    ).reset_index(drop=True)

    print(f"Total variants: {total_variants:,}")
    print(f"Retained variants: {len(data):,}")
    print(
        f"Excluded variants: "
        f"{total_variants - len(data):,}"
    )

    return data, total_variants


# --------------------------------------------------
# 3. Calculate cumulative chromosome positions
# --------------------------------------------------

def chromosome_positions(data):

    chromosome_ticks = []
    chromosome_labels = []

    data["genome_position"] = np.int64(0)

    offset = 0

    for chromosome, group in data.groupby(
        "chr", sort=True
    ):

        positions = group["pos"] + offset

        data.loc[
            group.index, "genome_position"
        ] = positions

        midpoint = (
            positions.min() + positions.max()
        ) / 2

        chromosome_ticks.append(midpoint)
        chromosome_labels.append(str(chromosome))

        offset += int(group["pos"].max())

    return data, chromosome_ticks, chromosome_labels


# --------------------------------------------------
# 4. Calculate QQ plot expected quantiles
# --------------------------------------------------

def calculate_qq(data):

    observed = np.sort(
        data["neglog10_p"].to_numpy()
    )[::-1]

    n = len(observed)

    # Expected p-values under the uniform null model.
    ranks = np.arange(1, n + 1, dtype=float)

    expected_p = ranks / (n + 1)

    expected = -np.log10(expected_p)

    return expected, observed


# --------------------------------------------------
# 5. Calculate genomic inflation factor
# --------------------------------------------------

def calculate_lambda(data):

    # Convert the median -log10(p) into log(p).
    # Using log probabilities avoids numerical underflow.
    median_logp = (
        -np.median(data["neglog10_p"])
        * np.log(10)
    )

    # Equivalent to a one-degree-of-freedom
    # chi-square inverse survival transformation.
    median_chisq = (
        ndtri_exp(median_logp - np.log(2)) ** 2
    )

    expected_median = chi2.ppf(0.5, df=1)

    lambda_gc = median_chisq / expected_median

    return lambda_gc


# --------------------------------------------------
# 6. Colorblind-safe palette and simulation
# --------------------------------------------------

def get_palette(simulate=False):

    # Colors from the Okabe-Ito colorblind-safe palette.
    colors = {
        "blue": "#0072B2",
        "orange": "#E69F00",
        "threshold": "#D55E00",
        "reference": "#666666"
    }

    if simulate:

        from matplotlib.colors import to_rgb

        cvd_space = {
            "name": "sRGB1+CVD",
            "cvd_type": "deuteranomaly",
            "severity": 100
        }

        for name, color in colors.items():

            simulated = cspace_convert(
                to_rgb(color),
                cvd_space,
                "sRGB1"
            )

            colors[name] = np.clip(
                simulated, 0, 1
            )

    return colors


# --------------------------------------------------
# 7. Create the two-panel figure
# --------------------------------------------------

def create_figure(
    data,
    ticks,
    labels,
    expected,
    observed,
    lambda_gc,
    threshold,
    output,
    simulate=False
):

    colors = get_palette(simulate)

    # Journal specifications:
    # 180 mm wide and 90 mm high.
    # All visible fonts are between 6 and 8 pt.
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 7,
        "axes.titlesize": 8,
        "axes.labelsize": 7,
        "xtick.labelsize": 6,
        "ytick.labelsize": 6,
        "legend.fontsize": 6,
        "axes.linewidth": 0.6,
        "pdf.fonttype": 42
    })

    # Object-oriented Figure and Axes interface.
    # Constrained layout automatically manages spacing.
    fig, (ax1, ax2) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(180 / 25.4, 90 / 25.4),
        layout="constrained",
        gridspec_kw={
            "width_ratios": [2, 1]
        }
    )

    # -----------------------------
    # Panel A: Manhattan plot
    # -----------------------------

    for chromosome, group in data.groupby("chr"):

        color = (
            colors["blue"]
            if chromosome % 2 == 1
            else colors["orange"]
        )

        ax1.scatter(
            group["genome_position"],
            group["neglog10_p"],
            color=color,
            s=1,
            alpha=0.7,
            linewidths=0,
            rasterized=True
        )

    significance_line = -np.log10(threshold)

    ax1.axhline(
        y=significance_line,
        color=colors["threshold"],
        linestyle="--",
        linewidth=0.8,
        label=f"p = {threshold:.1e}"
    )

    ax1.set_xticks(ticks)
    ax1.set_xticklabels(labels, rotation=90)

    ax1.set_xlabel("Chromosome")
    ax1.set_ylabel(r"$-\log_{10}(p)$")
    ax1.set_title(
        "A. Manhattan plot",
        loc="left",
        fontweight="bold"
    )

    ax1.set_ylim(bottom=0)
    ax1.margins(x=0.01)

    ax1.legend(
        loc="upper right",
        frameon=False
    )

    # -----------------------------
    # Panel B: QQ plot
    # -----------------------------

    # Retain representative ranks for visualization.
    # All retained variants are used for calculations.
    n = len(expected)

    if n > 100000:

        indices = np.unique(
            np.concatenate([
                np.arange(min(10000, n)),
                np.linspace(
                    0, n - 1, 100000,
                    dtype=int
                )
            ])
        )

    else:
        indices = np.arange(n)

    ax2.scatter(
        expected[indices],
        observed[indices],
        color=colors["blue"],
        s=2,
        alpha=0.8,
        linewidths=0,
        rasterized=True
    )

    # Reference line representing the null expectation.
    limit = max(
        float(expected.max()),
        float(observed.max())
    )

    ax2.plot(
        [0, limit],
        [0, limit],
        color=colors["reference"],
        linestyle="--",
        linewidth=0.8,
        zorder=0
    )

    ax2.set_xlim(0, float(expected.max()) * 1.05)
    ax2.set_ylim(0, limit * 1.05)

    ax2.set_aspect("auto")

    ax2.set_xlabel(
        r"Expected $-\log_{10}(p)$"
    )

    ax2.set_ylabel(
        r"Observed $-\log_{10}(p)$"
    )

    ax2.set_title(
        "B. QQ plot",
        loc="left",
        fontweight="bold"
    )

    # Display genomic inflation factor on the QQ panel.
    ax2.text(
        0.05,
        0.95,
        rf"$\lambda_{{GC}} = {lambda_gc:.3f}$",
        transform=ax2.transAxes,
        fontsize=7,
        verticalalignment="top"
    )

    for ax in (ax1, ax2):

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.tick_params(
            direction="out",
            length=2,
            width=0.6
        )

    if simulate:

        fig.suptitle(
            "Simulated deuteranopia",
            fontsize=8
        )

    # Preserve the exact physical figure dimensions.
    fig.savefig(
        output,
        format="pdf",
        dpi=600,
        facecolor="white"
    )

    plt.close(fig)

    print(f"Figure saved: {output}")


# --------------------------------------------------
# 8. Write figure caption and summary statistics
# --------------------------------------------------

def write_caption(
    output,
    data,
    total_variants,
    lambda_gc,
    threshold
):

    significant = int(
        (
            data["neglog10_p"]
            >= -np.log10(threshold)
        ).sum()
    )

    # Descriptive interpretation of genomic inflation.
    # These ranges are heuristic, not formal cutoffs.
    if lambda_gc < 0.95:

        interpretation = (
            "The genomic inflation factor suggests "
            "deflation of the median test statistic, "
            "which may reflect conservative testing."
        )

    elif lambda_gc <= 1.05:

        interpretation = (
            "The genomic inflation factor is close "
            "to one, suggesting limited inflation "
            "of the median test statistic."
        )

    else:

        interpretation = (
            "The genomic inflation factor indicates "
            "inflation of the median test statistic. "
            "Possible explanations include polygenic "
            "effects, sample size, population structure "
            "or other sources of confounding."
        )

    caption = (
        "Figure 1. Manhattan and quantile–quantile (QQ) plots "
        "of ischemic heart disease GWAS summary statistics "
        "from Pan-UK Biobank (phenocode 411, both sexes, "
        "European ancestry).\\n\\n"

        f"Of the {total_variants:,} input variants, "
        f"{len(data):,} high-confidence autosomal variants "
        "with valid genomic positions and association "
        "p-values were retained for analysis.\\n\\n"

        "Panel A: The Manhattan plot displays genomic "
        "positions across autosomal chromosomes against "
        "−log₁₀(p). Alternating chromosome colors distinguish "
        "individual chromosomes. The horizontal dashed line "
        "represents the genome-wide significance threshold "
        f"(p = {threshold:.1e}). A total of {significant:,} "
        "variants reached genome-wide significance.\\n\\n"

        "Panel B: The QQ plot compares observed −log₁₀(p) "
        "values with expected values under the null distribution. "
        f"The genomic inflation factor (λGC = {lambda_gc:.3f}). "
        f"{interpretation} Upward deviation in the upper tail "
        "may reflect genuine genetic associations, although "
        "confounding cannot be excluded.\\n\\n"

        "The figure uses a colorblind-safe Okabe–Ito palette "
        "and is exported as a PDF at 180 × 90 mm, with main "
        "font sizes of 6–8 pt. A simulated deuteranopia version "
        "is provided to demonstrate visual accessibility.\\n\\n"

        "Data source: https://pan.ukbb.broadinstitute.org/phenotypes\\n"
    )

    caption_path = output.parent / "figure_caption.txt"

    caption_path.write_text(
        caption,
        encoding="utf-8"
    )

    print(f"Caption saved: {caption_path}")
    print(f"Significant variants: {significant:,}")


# --------------------------------------------------
# 9. Main program
# --------------------------------------------------

def main():

    args = parse_arguments()

    output = Path(args.output)

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    print("Loading GWAS summary statistics...")

    data, total_variants = load_gwas(args.input)

    data, ticks, labels = chromosome_positions(data)

    expected, observed = calculate_qq(data)

    lambda_gc = calculate_lambda(data)

    print(f"Genomic inflation factor: {lambda_gc:.3f}")

    # Generate the original journal-ready figure.
    create_figure(
        data,
        ticks,
        labels,
        expected,
        observed,
        lambda_gc,
        args.threshold,
        output
    )

    # Generate the simulated deuteranopia figure.
    simulated_output = output.with_name(
        output.stem + "_deuteranopia.pdf"
    )

    create_figure(
        data,
        ticks,
        labels,
        expected,
        observed,
        lambda_gc,
        args.threshold,
        simulated_output,
        simulate=True
    )

    write_caption(
        output,
        data,
        total_variants,
        lambda_gc,
        args.threshold
    )

    print("GWAS plotting completed successfully.")


if __name__ == "__main__":
    main()
