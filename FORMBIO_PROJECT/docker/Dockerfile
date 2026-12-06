# FormBio Project - PacBio Iso-Seq Workflow
# Author: Esther Krama

# Use a pinned Miniforge base image for reproducibility.
FROM condaforge/miniforge3@sha256:006e761a6dcdb6e19e885c54616cad054c960a1191ce92fdf6fbbb9b34e9a279

# Identify the author and purpose of the Docker image.
LABEL maintainer="Esther Krama"
LABEL description="PacBio Iso-Seq RNA sequencing analysis"
LABEL version="2.0"

# Configure Conda channels for bioinformatics packages.
# Strict channel priority helps reduce dependency conflicts.
RUN conda config --add channels bioconda && \
    conda config --add channels conda-forge && \
    conda config --set channel_priority strict

# Environment 1: PacBio sequencing and alignment tools.
# pbccs generates high-accuracy consensus reads.
# lima removes primers and demultiplexes samples.
# isoseq refines, clusters and collapses transcripts.
# pbmm2 performs splice-aware genome alignment.
# samtools processes and inspects alignment files.
# Python and pandas support read-count processing.
RUN conda create -y -n pacbio \
    pbccs=6.4.0 \
    lima=26.2.1 \
    isoseq=26.2.0 \
    pbmm2=26.2.99 \
    samtools=1.25 \
    python=3.11.18 \
    pandas=3.1.2

# Environment 2: Transcript classification and quality control.
# SQANTI3 identifies known and novel transcript structures
# and evaluates transcript quality.
RUN conda create -y -n sqanti \
    sqanti3=6.1

# Environment 3: Statistical analysis and visualization.
# DESeq2 performs differential expression analysis.
# IsoformSwitchAnalyzeR evaluates differential isoform usage
# and alternative splicing.
# ggplot2 generates statistical visualizations.
RUN conda create -y -n rnaseq \
    r-base=4.5.3 \
    bioconductor-deseq2=1.50.2 \
    bioconductor-isoformswitchanalyzer=2.12.0 \
    r-ggplot2=4.0.5

# Environment 4: Genome visualization.
# IGV visualizes alignments and transcript structures.
# A separate environment isolates its dependencies.
RUN conda create -y -n visualization \
    igv=2.19.9

# Remove cached installation packages to reduce image size.
RUN conda clean --all --yes

# Define the default working directory inside the container.
WORKDIR /workspace

# Make PacBio executables available by default.
# Other environments can be accessed using conda run.
ENV PATH="/opt/conda/envs/pacbio/bin:${PATH}"

# Start an interactive Bash shell by default.
CMD ["/bin/bash"]
