# FormBio Final Project Report

Author: Esther Krama
Problem Set: 2 - FormBio
Date: December 2026

## 1. Introduction

Bioinformatics combines computational methods,
biological knowledge and data management to
address complex genomic research questions.

This project focuses on four areas of
bioinformatics: genetic data integration,
long-read RNA sequencing workflow design,
reproducible software environments and
relational database development.

The objectives are to:

- Demonstrate previous bioinformatics programming
  and genetic data integration experience.
- Design a PacBio Iso-Seq workflow for transcript
  identification and expression analysis.
- Develop and verify a reproducible Docker
  environment for the proposed workflow.
- Design a relational database for mammoth
  genetic variants and biological annotations.

## 2. Question 1: Existing GitHub Repository



### Background

The assignment provides the option of submitting
an existing GitHub repository instead of
performing the guide RNA ranking analysis.

I selected my previously developed personal
genomics dashboard because it demonstrates
bioinformatics programming, genetic data
processing and interactive visualization.

### Methods

The dashboard integrates ancestry information,
genetic variants and trait annotations.

The project contains three main scripts:

- annotate_vcf.py:
  Processes and annotates genetic variants.

- etl_pipeline.sh:
  Performs data extraction, transformation
  and loading.

- app.py:
  Provides an interactive Streamlit dashboard
  for exploring integrated genetic information.

Python and Bash were selected to support
data processing and workflow automation.

Streamlit was selected because it provides
an interactive interface for exploring
processed genetic information.

### Results

The dashboard was developed and tested during
the previous coursework assignment.

The three scripts were uploaded to GitHub
and are available through the following commit:

https://github.com/kramaesther-maker/Coursework-and-assignments-for-GENE5145/commit/1d7c4da1db65cb72db38d12284b1c92ab214bf4e

The project demonstrates the integration of
different genomic data types into a single
interactive application.

### Limitations

The guide RNA ranking and exonic off-target
filtering analyses were not performed because
the existing repository alternative was selected.

The repository contains the selected scripts
rather than all original datasets and generated
results.

Additional setup documentation would improve
independent reproducibility of the dashboard.

## 3. Question 2: PacBio Iso-Seq Workflow

### Background

Alternative splicing allows a single gene
to produce multiple transcript isoforms.

Short-read RNA sequencing may require
computational reconstruction of transcripts,
which can make complex isoform identification
challenging.

PacBio Iso-Seq provides long reads that can
span multiple splice junctions and support
full-length transcript characterization.

### Objective

The proposed workflow addresses three
customer requirements:

1. Determine the number of reads per gene.
2. Identify alternatively spliced transcripts.
3. Identify differentially expressed isoforms.

### Methods and Tool Selection

| Workflow Stage | Selected Tool | Justification |
|---|---|---|
| HiFi read generation | CCS | Generates accurate consensus reads |
| Primer removal | Lima | Supports PacBio primer removal and demultiplexing |
| Refinement and clustering | Iso-Seq | Processes full-length transcript reads |
| Genome alignment | pbmm2 | Supports splice-aware PacBio alignment |
| Alignment processing | SAMtools | Supports BAM processing and inspection |
| Transcript collapsing | Iso-Seq | Creates nonredundant transcript models |
| Transcript classification | SQANTI3 | Identifies known and novel transcript structures |
| Quantification | Python and pandas | Processes sample-specific read counts |
| Differential expression | DESeq2 | Models count data and biological variability |
| Differential isoform usage | IsoformSwitchAnalyzeR | Evaluates relative isoform usage and splicing |
| Visualization | ggplot2 and IGV | Supports statistical and genomic visualization |

A common transcript catalog is proposed to
ensure consistent transcript identifiers
across biological samples.

Original read-support information must be
preserved throughout clustering and transcript
collapsing to prevent incorrect quantification.

Gene-level counts and isoform-level counts
will be analyzed separately.

### Proposed Analytical Parameters

| Parameter | Proposed Value |
|---|---|
| Minimum HiFi read accuracy | Q20 (99%) |
| Initial biological replication | 3 replicates per condition |
| Novel isoform read support | At least 2 independent reads |
| Expression filtering | At least 10 reads in 3 samples |
| Adjusted p-value | < 0.05 |
| Absolute log2 fold change | >= 1 |
| Absolute isoform fraction change | >= 0.10 |

These values are proposed starting points
rather than universal requirements.

They should be adjusted according to
sequencing depth, biological variability
and experimental objectives.

### Alternative Approaches

Minimap2 was considered as an alternative
to pbmm2 for splice-aware alignment.

FLAIR, TALON and IsoQuant represent
alternative approaches to transcript
identification or quantification.

edgeR could be used instead of DESeq2
for count-based differential expression.

The selected workflow prioritizes tools
designed for PacBio data and established
statistical analysis methods.

### Expected Results and Interpretation

The proposed workflow would generate:

- Gene-level and isoform-level count matrices.
- Known and novel transcript classifications.
- Alternative splicing classifications.
- Differentially expressed genes and isoforms.
- Differential isoform usage results.
- Statistical and genomic visualizations.

Differential isoform expression measures
changes in the abundance of an individual
transcript between conditions.

Differential isoform usage measures changes
in the relative contribution of an isoform
to the total expression of its parent gene.

For example, a gene may produce two isoforms.

| Measurement | Condition A | Condition B |
|---|---|---|
| Isoform 1 read count | 80 | 20 |
| Isoform 2 read count | 20 | 80 |
| Total gene read count | 100 | 100 |
| Isoform 1 fraction | 0.80 | 0.20 |
| Isoform 2 fraction | 0.20 | 0.80 |

In this hypothetical example, total gene
expression remains unchanged, but the
relative usage of both isoforms changes
by 60 percentage points.

This illustrates why gene-level expression
analysis alone may not detect biologically
important changes in transcript usage.

The example is illustrative and does not
represent experimentally generated data
or establish statistical significance.

### Limitations

The workflow was developed as a thought
exercise, as specified in the assignment.

No actual RNA sequencing dataset was analyzed.

Sequencing depth, RNA quality, reference
annotation completeness and ambiguous read
assignments may affect transcript detection
and expression estimates.

Novel transcript structures require
appropriate quality assessment and may
require independent experimental validation.

The detailed workflow is provided in:

documentation/PacBio_IsoSeq_Workflow.md

## 4. Question 3: Docker Environment

### Background

Bioinformatics workflows frequently require
software packages with different programming
languages and dependency requirements.

Differences in software versions and operating
environments can affect reproducibility.

Docker provides a standardized environment
for installing and distributing software.

### Methods

A Dockerfile was developed using Miniforge,
Conda, Bioconda and conda-forge.

Four separate Conda environments were created:

| Environment | Purpose |
|---|---|
| pacbio | Sequencing, alignment and count processing |
| sqanti | Transcript classification and quality control |
| rnaseq | Statistical analysis and visualization |
| visualization | Genome visualization |

Separate environments were selected to reduce
potential dependency conflicts between PacBio,
Python, R and Java-based software.

Strict Conda channel priority was used to
support consistent dependency resolution.

The initial Docker image, version 1.0,
was successfully built to establish
software installation compatibility.

However, the initial Dockerfile did not
pin the base image or primary package
versions.

The installed software versions were
retrieved and used to develop version 2.0.

The revised Dockerfile pins the Miniforge
base image digest and all 13 primary
software packages.

### Build Command

From the project root directory:

```bash
docker build -t esther-formbio-isoseq:2.0 ./docker
```

### Actual Build Results

| Feature | Version 1.0 | Version 2.0 |
|---|---|---|
| Image ID | 65e5b8acaef0 | 8ff80ea96bad |
| Reported disk usage | 13.6 GB | 13.6 GB |
| Base image pinned | No | Yes |
| Primary packages pinned | No | Yes |
| Conda environments | 4 | 4 |
| Build status | Successful | Successful |

The final Docker build completed all
13 build steps successfully.

### Software Verification Results

| Software | Version | Result |
|---|---|---|
| CCS | 6.4.0 | Passed |
| Lima | 26.2.1 | Passed |
| Iso-Seq | 26.2.0 | Passed |
| pbmm2 | 26.2.99 | Passed |
| SAMtools | 1.25 | Passed |
| SQANTI3 | 6.1 | Passed |
| R | 4.5.3 | Passed |
| DESeq2 | 1.50.2 | Passed |
| IsoformSwitchAnalyzeR | 2.12.0 | Passed |
| ggplot2 | 4.0.5 | Passed |
| Python | 3.11.18 | Passed |
| pandas | 3.1.2 | Passed |
| IGV | 2.19.9 | Installation confirmed |

Twelve software components passed execution,
version, import or library-loading checks.

IGV installation was confirmed through
the Conda package listing.

### Results and Interpretation

The successful build demonstrates that
the required primary software packages
can be installed within one Docker image
using separate Conda environments.

Version pinning improved reproducibility
without increasing the reported image
disk usage.

Version 2.0 was selected for submission
because it provides better documentation
and version control than version 1.0.

### Limitations

The Docker verification tests establish
software availability but do not establish
end-to-end analytical performance.

IGV was not launched graphically on
the remote server.

Although the base image and primary
packages are pinned, transitive
dependencies are not fully locked.

The image requires approximately
13.6 GB of disk space.

A clean-clone build remains to be
independently verified.

The Dockerfile and detailed verification
report are provided in:

docker/Dockerfile

documentation/Docker_Verification.md

### Clean-Clone Reproducibility Verification

#### Method

On December 6, 2026, a fresh copy of the GitHub repository
was cloned using GitHub Desktop. All six project files were
transferred to a separate directory on geneshark using WinSCP.

The Docker image was rebuilt with the --no-cache option to
prevent reuse of previously cached build layers.

#### Results

| Parameter | Result |
|---|---|
| Project files retrieved | 6 of 6 |
| Docker build steps | 13 of 13 |
| Image tag | esther-formbio-isoseq:clean-test |
| Image ID | 1736fceff1e3 |
| Build cache | Disabled |
| Build status | Successful |
| PacBio and alignment tools | Passed |
| SQANTI3 | Passed |
| R and Bioconductor packages | Passed |
| Python 3.11.18 | Confirmed |
| pandas 3.1.2 | Confirmed |
| IGV 2.19.9 | Installation confirmed |

#### Interpretation

The successful clean-clone build demonstrates that the submitted
Dockerfile can recreate the required software environment
without relying on previously cached build layers.

Separating the software into four Conda environments and
pinning the primary package versions supported successful
installation and software verification.

#### Limitations and Future Improvements

The reproducibility test verified software installation and
accessibility rather than biological analysis performance.
No PacBio sequencing dataset was processed, and the IGV
graphical interface was not tested.

Future improvements include locking transitive dependencies,
testing the workflow with representative PacBio sequencing
data, and automating the analysis using a workflow management
system such as Nextflow or Snakemake.

#### Final Reproducibility Assessment

All planned clean-clone software verification tests passed.
These results provide evidence that the submitted Dockerfile
can reproduce the proposed software environment.

## 5. Question 4: Mammoth Relational Database

### Background

Comparative genomics requires the integration
of genetic variants, individual genotypes,
gene annotations and biological information.

Storing all information in a single table
could introduce unnecessary duplication
and make data management difficult.

A relational database separates related
entities into connected tables.

### Objective

Design a relational database that stores
genetic variants in individual mammoths
and connects those variants to gene effects,
pathways and phenotypes.

### Methods and Database Design

The proposed schema contains nine tables.

| Table | Purpose |
|---|---|
| specimens | Individual mammoth metadata |
| variants | Unique genetic variants |
| specimen_variants | Individual genotypes and sequencing evidence |
| genes | Gene identifiers and genomic information |
| variant_annotations | Predicted gene and transcript effects |
| pathways | Biological pathway information |
| gene_pathways | Gene-pathway associations |
| phenotypes | Phenotypic trait information |
| gene_phenotypes | Gene-phenotype associations and evidence |

Primary keys uniquely identify records.

Foreign keys establish relationships
between tables.

Composite primary keys prevent duplicate
associations within linking tables.

A unique constraint on reference genome,
chromosome, position, reference allele
and alternate allele prevents duplicate
normalized variant records.

### Entity Relationship Diagram

```mermaid
erDiagram
    specimens ||--o{ specimen_variants : contains
    variants ||--o{ specimen_variants : occurs_in
    variants ||--o{ variant_annotations : has
    genes o|--o{ variant_annotations : affected_by
    genes ||--o{ gene_pathways : participates_in
    pathways ||--o{ gene_pathways : includes
    genes ||--o{ gene_phenotypes : associated_with
    phenotypes ||--o{ gene_phenotypes : associated_with
```

### Design Justification

The specimen_variants table supports a
many-to-many relationship between specimens
and variants.

For example, if the same genetic variant
occurs in several mammoths, the variant
is stored once in the variants table.

Individual genotypes are recorded in
the specimen_variants table.

This reduces duplication while preserving
individual-specific genetic information.

The variant_annotations table allows
a single variant to have multiple
predicted gene or transcript effects.

Nullable gene identifiers accommodate
intergenic variants.

Gene-pathway and gene-phenotype linking
tables support multiple biological
associations for individual genes.

### Expected Applications

The proposed database would support:

- Identification of variants in individual mammoths.
- Comparison of shared and unique variants.
- Identification of genes affected by variants.
- Retrieval of predicted high-impact variants.
- Investigation of biological pathways.
- Exploration of candidate genetic adaptations.

Potential research applications include
investigating genes associated with cold
tolerance, hair growth and fat metabolism.

These are proposed applications rather
than confirmed biological findings.

### Limitations

The database was designed conceptually
and has not been implemented or populated.

The design assumes one specimen represents
one individual mammoth.

Multiple specimens from the same animal
would require an additional animals table.

Ancient DNA degradation, sequencing errors
and reference genome bias may affect
variant interpretation.

Gene-phenotype associations inferred
from related species should not be
treated as direct evidence of mammoth
phenotypes.

PostgreSQL could be used for a larger
implementation, while SQLite could
support a smaller prototype.

The detailed schema is provided in:

database/Mammoth_Database_Schema.md

## 6. Overall Results

| Question | Deliverable | Outcome |
|---|---|---|
| Q1 | Existing GitHub repository | Selected and documented |
| Q2 | PacBio Iso-Seq workflow | Designed |
| Q3 | Version-pinned Dockerfile | Built and verified |
| Q4 | Mammoth relational database | Designed |
| Documentation | README and technical reports | Prepared |

The main experimentally verified
technical result is the successful
Docker build and software verification.

The Iso-Seq workflow and mammoth
database represent proposed solutions
to the instructor's design questions.

## 7. Future Improvements

With additional time, I would:

- Improve the reproducibility documentation
  for the personal genomics dashboard.

- Evaluate the proposed Iso-Seq workflow
  using a small public PacBio dataset.

- Compare transcript identification and
  quantification across alternative tools.

- Perform sensitivity analysis using
  different filtering thresholds.

- Export explicit Conda environment
  specifications to lock dependencies.

- Evaluate smaller Docker images to
  reduce storage requirements.

- Automate the RNA sequencing workflow
  using Nextflow or Snakemake.

- Implement and test the mammoth database
  using representative genomic data.

## 8. Conclusion

This project demonstrates the application
of computational methods to genetic data
integration, transcriptomics, software
reproducibility and genomic database design.

The PacBio Iso-Seq workflow addresses
gene-level quantification, alternative
splicing and differential isoform expression.

The Docker environment was successfully
built and verified, with pinned primary
software versions and a pinned base image.

The mammoth database schema provides a
structured approach to organizing genetic
variants and their biological annotations.

An important aspect of this project was
improving the initial implementation
through version pinning, software
verification, documentation and explicit
database design constraints.

## 9. References

1. PacBio. Iso-Seq Documentation.
   https://isoseq.how/

2. PacBio. pbmm2.
   https://github.com/PacificBiosciences/pbmm2

3. Conesa Lab. SQANTI3.
   https://github.com/ConesaLab/SQANTI3

4. Bioconductor. DESeq2.
   https://bioconductor.org/packages/DESeq2/

5. Bioconductor. IsoformSwitchAnalyzeR.
   https://bioconductor.org/packages/IsoformSwitchAnalyzeR/

6. SAMtools and HTSlib Documentation.
   https://www.htslib.org/

7. Integrative Genomics Viewer.
   https://igv.org/

8. Bioconda Documentation.
   https://bioconda.github.io/

9. Docker Documentation.
   https://docs.docker.com/

10. PostgreSQL Documentation.
    https://www.postgresql.org/docs/

11. SQLite Documentation.
    https://www.sqlite.org/docs.html

12. FLAIR.
    https://github.com/BrooksLabUCSC/flair

13. TALON.
    https://github.com/mortazavilab/TALON

14. IsoQuant.
    https://github.com/ablab/IsoQuant
