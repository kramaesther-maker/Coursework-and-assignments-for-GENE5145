# Question 2: PacBio Iso-Seq RNA Sequencing Workflow

Author: Esther Krama
Project: FormBio

## 1. Background and Objective

PacBio Iso-Seq technology uses long-read sequencing
to characterize full-length RNA transcripts.

Unlike short-read RNA sequencing, long reads can
span multiple splice junctions within a single
transcript, reducing the need to reconstruct
transcript structures from short fragments.

The proposed workflow addresses three objectives:

1. Determine the number of reads per gene.
2. Identify alternatively spliced transcript isoforms.
3. Identify differentially expressed isoforms
   between experimental conditions.

## 2. Required Inputs

- Raw PacBio subreads or HiFi reads in BAM format.
- Reference genome in FASTA format.
- Reference gene annotation in GTF or GFF3 format.
- Primer and barcode sequences, where applicable.
- Sample metadata and experimental conditions.
- Biological replicates.

At least three biological replicates per condition
are recommended as an initial experimental design,
although the appropriate sample size depends on
biological variability and statistical power.

The reference genome and gene annotation must
correspond to the same genome assembly.

## 3. Proposed Workflow

### Step 1: Generate High-Accuracy HiFi Reads

Tool: CCS (Circular Consensus Sequencing)

Input:
Raw PacBio subreads.

Method:
Generate consensus sequences from repeated
observations of the same DNA molecule.

A minimum predicted read accuracy of 99% (Q20)
is proposed for HiFi read selection.

Output:
High-accuracy HiFi reads in BAM format.

Justification:
Accurate reads reduce sequencing errors that could
otherwise affect splice junction identification
and transcript classification.

Alternative:
Use sequencing-provider-generated HiFi reads
and skip CCS processing when these are available.

### Step 2: Primer Removal and Demultiplexing

Tool: Lima

Input:
HiFi reads and appropriate primer sequences.

Method:
Identify and remove sequencing primers.
Separate reads by sample barcode when multiplexed
libraries are used.

Preserve sample identity throughout processing.

Output:
Primer-trimmed and demultiplexed reads.

Justification:
Lima is designed for PacBio sequencing data and
supports accurate primer and barcode identification.

Alternative:
Use demultiplexed reads supplied by the sequencing
provider when primer removal has already been
completed.

### Step 3: Read Refinement and Clustering

Tool: Iso-Seq (isoseq)

Input:
Primer-trimmed reads.

Method:
Use isoseq refine to identify full-length
non-chimeric reads, remove poly(A) tails and
filter artificial concatemers.

Require evidence of a poly(A) tail when appropriate
for the library preparation protocol.

Use isoseq cluster2 to group similar full-length
reads into representative transcript sequences.

Retain sample-specific read identifiers and
read-support information for quantification.

Output:
- Full-length non-chimeric reads.
- Clustered transcript sequences.
- Read-support information.

Justification:
The Iso-Seq software is specifically designed
for PacBio full-length transcript processing.

Clustering reduces redundant transcript sequences
while retaining information about transcript support.

Alternative:
A reference-guided workflow can align full-length
reads directly and use tools such as FLAIR or
TALON to identify transcript models.

### Step 4: Reference Genome Alignment

Tools: pbmm2 and SAMtools

Input:
Clustered transcript sequences and reference genome.

Method:
Align transcript sequences to the reference genome
using the pbmm2 ISOSEQ alignment preset.

Sort and index alignment files using SAMtools
where required.

Assess alignment quality, mapping rates and
ambiguous alignments.

Output:
Sorted and indexed alignment BAM files.

Justification:
pbmm2 is optimized for PacBio sequencing data
and supports splice-aware transcript alignment.

Splice-aware alignment allows reads to span
exon-exon junctions while accounting for introns.

Alternative:
Minimap2 with an appropriate splice-aware preset.

### Step 5: Transcript Collapsing and Catalog Creation

Tool: Iso-Seq collapse

Input:
Aligned transcript sequences and associated
read-support information.

Method:
Collapse redundant transcript models based on
genomic coordinates and splice junction structures.

Construct a common nonredundant transcript catalog
across experimental samples.

Preserve the relationship between original reads,
sample identifiers and transcript models.

Output:
- Nonredundant transcript annotation.
- Transcript identifiers.
- Read-support information.

Justification:
A common transcript catalog ensures that equivalent
isoforms can be compared across samples.

Independent transcript identifiers generated for
each sample may otherwise complicate comparisons.

Alternative:
FLAIR or TALON for reference-guided transcript
identification and catalog construction.

### Step 6: Transcript Classification and Quality Control

Tool: SQANTI3

Input:
Transcript annotation, reference genome and
reference gene annotation.

Method:
Classify transcripts according to their relationship
with known reference transcripts.

Important structural categories include:

- Full Splice Match (FSM).
- Incomplete Splice Match (ISM).
- Novel In Catalog (NIC).
- Novel Not In Catalog (NNC).

Evaluate potential artifacts, including:

- Internal priming.
- Reverse transcriptase switching.
- Unsupported or suspicious splice junctions.
- Low transcript read support.

A minimum of two independent supporting reads
is proposed as an initial screening threshold
for novel isoforms.

This threshold should be evaluated against
sequencing depth and experimental design.
Rare but biologically relevant transcripts
may require additional investigation.

Output:
- Transcript classification table.
- Quality-control reports.
- Filtered transcript catalog.

Justification:
SQANTI3 distinguishes known and novel transcript
structures and helps identify potential artifacts.

A novel transcript should not automatically be
considered a validated biological discovery.

Alternative:
TALON transcript annotation and filtering.

### Step 7: Gene and Isoform Quantification

Tools: Iso-Seq read-support outputs, Python and pandas

Input:
Filtered transcript catalog and original
sample-specific read-support information.

Method:
Assign original supporting reads to transcript
models in the common catalog.

Generate a raw count matrix with transcripts
as rows and biological samples as columns.

Map transcript identifiers to gene identifiers
using the transcript annotation.

Aggregate transcript counts to obtain gene-level
counts.

Each original read should contribute no more than
one count to the selected quantification level.

Reads assigned ambiguously to multiple isoforms
should be excluded from isoform-specific counting
or resolved using a documented assignment method.

Reads that map unambiguously to a gene but not
to a specific isoform may still contribute to
gene-level counts if handled separately without
double-counting.

Output:
- Gene-level raw count matrix.
- Isoform-level raw count matrix.
- Transcript-to-gene mapping table.
- Read-assignment quality-control summary.

Justification:
Python and pandas provide flexible processing
of read-support tables and sample metadata.

Preserving original read counts is essential
because clustered transcript sequences do not
represent individual sequencing reads.

Alternative:
Use a long-read transcript quantification tool
such as IsoQuant or an appropriate TALON workflow.

### Step 8: Differential Gene and Isoform Expression

Tool: DESeq2

Input:
Raw count matrices and sample metadata.

Method:
Analyze gene-level and isoform-level count
matrices separately.

Use a negative binomial statistical model to
estimate expression differences between conditions.

A basic experimental design is:

~ condition

When relevant and statistically appropriate,
include batch information:

~ batch + condition

Proposed initial filtering:
Retain features with at least 10 reads in at
least three biological samples, assuming three
replicates per condition.

Apply DESeq2 normalization and Benjamini-Hochberg
multiple-testing correction.

Proposed significance criteria:

- Adjusted p-value < 0.05.
- Absolute log2 fold change >= 1.

These thresholds represent proposed reporting
criteria rather than universal requirements.

Output:
- Normalized expression values.
- Log2 fold changes.
- P-values and adjusted p-values.
- Differentially expressed genes and isoforms.

Justification:
DESeq2 accounts for biological variability and
differences in sequencing depth using count-based
statistical models.

Alternative:
edgeR, which also supports count-based differential
expression analysis.

### Step 9: Alternative Splicing and Differential Isoform Usage

Tool: IsoformSwitchAnalyzeR

Input:
Isoform counts, transcript annotation,
transcript-to-gene mapping and sample metadata.

Method:
Calculate the relative contribution of each
isoform to its parent gene.

Evaluate changes in isoform usage between
experimental conditions using an appropriate
statistical testing method supported by the package.

Investigate alternative splicing events such as:

- Exon skipping.
- Intron retention.
- Alternative 5-prime splice sites.
- Alternative 3-prime splice sites.
- Alternative first or last exons.

Proposed reporting criteria:

- Adjusted p-value < 0.05.
- Absolute difference in isoform fraction >= 0.10.

A difference in isoform fraction of 0.10 represents
a 10-percentage-point change in relative usage.

Output:
- Differential isoform usage results.
- Isoform fraction estimates.
- Alternative splicing classifications.
- Candidate isoform switches.

Justification:
Differential isoform expression and differential
isoform usage answer different biological questions.

An isoform may increase in expression because
the entire gene is more highly expressed.

Alternatively, the relative usage of an isoform
may change even when total gene expression
remains approximately constant.

IsoformSwitchAnalyzeR helps distinguish these
patterns and investigate potential consequences.

Alternative:
DRIMSeq or DEXSeq-based differential isoform
usage analysis.

### Step 10: Visualization and Reporting

Tools: R, ggplot2 and IGV

Input:
Expression results, transcript annotations
and genomic alignment files.

Method:
Generate visualizations including:

- Principal component analysis plots.
- Expression heatmaps.
- Volcano plots.
- Isoform usage plots.
- Transcript structure visualizations.
- Genomic alignment and splice junction views.

Use IGV to inspect selected transcript structures
and supporting genomic alignments.

Output:
Figures, summary tables and interpretation reports.

Justification:
Visualization supports quality assessment,
identification of sample-level patterns and
interpretation of statistically significant results.

Alternative:
Other R visualization packages and genome
browsers such as JBrowse.

## 4. Workflow Summary

Raw PacBio subreads
        |
        v
CCS: HiFi read generation
        |
        v
Lima: Primer removal and demultiplexing
        |
        v
Iso-Seq: Refinement and clustering
        |
        v
pbmm2: Splice-aware genome alignment
        |
        v
Iso-Seq collapse: Common transcript catalog
        |
        v
SQANTI3: Classification and quality control
        |
        v
Python/pandas: Gene and isoform quantification
        |
        +-----------------------------+
        |                             |
        v                             v
DESeq2                       IsoformSwitchAnalyzeR
Differential expression      Differential isoform usage
        |                             |
        +-----------------------------+
                      |
                      v
              Visualization and reporting

## 5. Expected Results and Interpretation

| Objective | Expected Output |
|---|---|
| Reads per gene | Gene-level raw count matrix |
| Reads per isoform | Isoform-level raw count matrix |
| Alternative splicing | Transcript structures and splicing classifications |
| Differential isoform expression | Fold changes and adjusted p-values |
| Differential isoform usage | Changes in relative isoform fractions |
| Transcript validation | Quality-control reports and alignment visualization |

For example, a gene may produce two transcript
isoforms with different exon structures.

If one isoform becomes more abundant while the
other becomes less abundant, the gene may exhibit
an isoform switch without a substantial change
in total gene expression.

Such changes may affect protein structure,
functional domains or transcript stability.

This example is hypothetical and does not
represent an experimentally observed result.

## 6. Limitations

- Sequencing depth may limit detection of
  low-abundance transcripts.

- RNA degradation and incomplete transcripts
  may affect transcript identification.

- Reference genome and annotation quality
  influence transcript classification.

- Ambiguous read assignments may affect
  isoform quantification.

- Biological replication is necessary for
  reliable differential expression analysis.

- Statistical significance does not establish
  biological function or clinical relevance.

- Novel isoforms may require independent
  experimental validation.

- Proposed filtering thresholds may require
  adjustment based on actual data quality.

- The workflow has not been executed on an
  actual RNA sequencing dataset.

## 7. Future Improvements

- Evaluate the workflow using public PacBio
  Iso-Seq sequencing data.

- Compare transcript identification and
  quantification across alternative tools.

- Perform sensitivity analysis using different
  read-support and expression thresholds.

- Validate selected novel isoforms using
  independent experimental methods.

- Automate the workflow using Nextflow or
  Snakemake.

## 8. References and Software Documentation

PacBio Iso-Seq:
https://isoseq.how/

PacBio pbmm2:
https://github.com/PacificBiosciences/pbmm2

SQANTI3:
https://github.com/ConesaLab/SQANTI3

SAMtools:
https://www.htslib.org/

DESeq2:
https://bioconductor.org/packages/DESeq2/

IsoformSwitchAnalyzeR:
https://bioconductor.org/packages/IsoformSwitchAnalyzeR/

FLAIR:
https://github.com/BrooksLabUCSC/flair

TALON:
https://github.com/mortazavilab/TALON

IsoQuant:
https://github.com/ablab/IsoQuant

IGV:
https://igv.org/

## 9. Conclusion

The proposed PacBio Iso-Seq workflow combines
long-read sequencing, transcript identification,
quality control, expression quantification and
statistical analysis.

The selected tools address all three customer
requirements while supporting reproducibility
and biological interpretation.

The associated Dockerfile provides the primary
software environment required for the workflow.
