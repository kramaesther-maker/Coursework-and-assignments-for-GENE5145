# FormBio Final Project

**Author:** Esther Krama  
**Problem Set:** 2 - FormBio  
**Date:** December 2026

## 1. Project Overview

This project addresses four bioinformatics tasks:

1. Existing GitHub repository submission as an
   alternative to guide RNA ranking.
2. Design of a PacBio Iso-Seq RNA sequencing workflow.
3. Development and verification of a version-pinned
   Docker environment.
4. Design of a relational database for mammoth
   genetic variants and biological annotations.

## 2. Question 1: Personal Genomics Dashboard

The instructor permits submission of an existing
GitHub repository in place of the guide RNA analysis.

The selected project is a previously developed
personal genomics dashboard that integrates ancestry
information, genetic variants and trait annotations.

GitHub commit:

https://github.com/kramaesther-maker/Coursework-and-assignments-for-GENE5145/commit/1d7c4da1db65cb72db38d12284b1c92ab214bf4e

Relevant scripts:

- annotate_vcf.py: Genetic variant annotation.
- etl_pipeline.sh: Data extraction, transformation
  and loading.
- app.py: Interactive Streamlit dashboard.

The guide RNA ranking and exon filtering analyses
were not performed because the existing repository
alternative was selected.

## 3. Project Directory Structure

The intended submission directory is organized as
follows:

```text
FORMBIO_PROJECT/
├── README.md
├── docker/
│   └── Dockerfile
├── documentation/
│   ├── PacBio_IsoSeq_Workflow.md
│   ├── Docker_Verification.md
│   └── FormBio_Final_Report.md
└── database/
    └── Mammoth_Database_Schema.md
```

Original input datasets, temporary files and Docker
images are excluded from the intended submission.

## 4. System Requirements

- Docker installed and running.
- Linux x86_64 environment, or a compatible
  Docker platform.
- Internet access to retrieve the base image and
  Conda packages.
- Sufficient disk space for the Docker image and
  temporary installation files.

The final Docker image has a reported disk usage
of 13.6 GB. Additional space is required during
the build process.

## 5. Question 2: PacBio Iso-Seq Workflow

The proposed workflow addresses three objectives:

- Determine the number of reads per gene.
- Identify alternatively spliced transcript isoforms.
- Identify differentially expressed isoforms.

The workflow includes:

1. HiFi read generation using CCS.
2. Primer removal and demultiplexing using Lima.
3. Read refinement and clustering using Iso-Seq.
4. Splice-aware alignment using pbmm2.
5. Transcript collapsing using Iso-Seq.
6. Transcript classification and QC using SQANTI3.
7. Gene and isoform quantification using Python or R.
8. Differential expression analysis using DESeq2.
9. Differential isoform usage and alternative
   splicing analysis using IsoformSwitchAnalyzeR.
10. Visualization using ggplot2 and IGV.

Detailed workflow:

documentation/PacBio_IsoSeq_Workflow.md

This question is a thought exercise. No actual
RNA sequencing dataset was analyzed.

## 6. Question 3: Docker Build Instructions

After obtaining the project files, open a terminal
in the FORMBIO_PROJECT directory.

Verify Docker availability:

```bash
docker --version
```

Build the final Docker image:

```bash
docker build -t esther-formbio-isoseq:2.0 ./docker
```

Confirm that the image was created:

```bash
docker images esther-formbio-isoseq
```

Start an interactive container:

```bash
docker run --rm -it esther-formbio-isoseq:2.0
```

Exit the interactive container before running the
verification commands below.

```bash
exit
```

## 7. Conda Environments

Four separate Conda environments are included
to reduce software dependency conflicts.

| Environment | Purpose |
|---|---|
| pacbio | Sequencing, alignment and count processing |
| sqanti | Transcript classification and quality control |
| rnaseq | Statistical analysis and visualization |
| visualization | Genome visualization |

The PacBio executables are available through the
default container PATH.

Other environments can be accessed using
conda run.

## 8. Software Versions

| Software | Version |
|---|---|
| CCS (pbccs) | 6.4.0 |
| Lima | 26.2.1 |
| Iso-Seq | 26.2.0 |
| pbmm2 | 26.2.99 |
| SAMtools | 1.25 |
| SQANTI3 | 6.1 |
| R | 4.5.3 |
| DESeq2 | 1.50.2 |
| IsoformSwitchAnalyzeR | 2.12.0 |
| ggplot2 | 4.0.5 |
| Python | 3.11.18 |
| pandas | 3.1.2 |
| IGV | 2.19.9 |

The Dockerfile pins all 13 primary software
packages and the Miniforge base image digest.

## 9. Software Verification Commands

Run these commands from the host terminal.

### PacBio tools

```bash
docker run --rm esther-formbio-isoseq:2.0 bash -c 'ccs --version && lima --version && isoseq --version && pbmm2 --version && samtools --version'
```

### SQANTI3

```bash
docker run --rm esther-formbio-isoseq:2.0 conda run -n sqanti sqanti3_qc.py --help
```

### R packages

```bash
docker run --rm esther-formbio-isoseq:2.0 conda run -n rnaseq Rscript -e 'library(DESeq2); library(IsoformSwitchAnalyzeR); library(ggplot2); print("All R packages loaded successfully")'
```

### Python and pandas

```bash
docker run --rm esther-formbio-isoseq:2.0 python -c 'import sys; import pandas as pd; print("Python:", sys.version); print("Pandas:", pd.__version__)'
```

### IGV

```bash
docker run --rm esther-formbio-isoseq:2.0 conda list -n visualization igv
```

## 10. Docker Verification Results

The final Docker image was successfully built and
tested on the geneshark Linux server.

- Image name: esther-formbio-isoseq
- Image tag: 2.0
- Image ID: 8ff80ea96bad
- Reported disk usage: 13.6 GB
- Build steps completed: 13/13
- Execution and package-loading checks: Passed
- IGV installation: Confirmed

A detailed report is available in:

documentation/Docker_Verification.md

The image ID identifies the tested build and is
not guaranteed to be identical in future builds.

## 11. Question 4: Mammoth Relational Database

The proposed database contains nine tables:

- specimens
- variants
- specimen_variants
- genes
- variant_annotations
- pathways
- gene_pathways
- phenotypes
- gene_phenotypes

Primary keys and foreign keys establish
relationships between the tables.

Linking tables support many-to-many relationships
and reduce unnecessary data duplication.

The complete schema is available in:

database/Mammoth_Database_Schema.md

This is a conceptual database design. No actual
mammoth database was populated.

## 12. Reproducibility and Limitations

- The Dockerfile pins the base image digest and
  all primary software package versions.

- Transitive dependencies are not fully locked.

- The Docker image was successfully rebuilt and
  tested after version pinning.

- A clean-clone build has not yet been independently
  verified.

- Software installation and execution checks do
  not establish end-to-end analytical performance.

- IGV installation was confirmed without launching
  its graphical interface.

- The Iso-Seq workflow and mammoth database are
  proposed designs rather than completed biological
  analyses.

- Gene-phenotype associations inferred from related
  species should not be interpreted as direct
  evidence of mammoth phenotypes.

## 13. Future Improvements

- Export explicit Conda environment specifications
  to lock transitive dependencies.
- Evaluate the workflow using public PacBio data.
- Automate the workflow using Snakemake or Nextflow.
- Evaluate smaller Docker images.
- Implement the mammoth schema using PostgreSQL
  or SQLite when suitable data become available.

## 14. Software Documentation and References

- PacBio Iso-Seq:
  https://isoseq.how/

- PacBio pbmm2:
  https://github.com/PacificBiosciences/pbmm2

- SQANTI3:
  https://github.com/ConesaLab/SQANTI3

- DESeq2:
  https://bioconductor.org/packages/DESeq2/

- IsoformSwitchAnalyzeR:
  https://bioconductor.org/packages/IsoformSwitchAnalyzeR/

- SAMtools:
  https://www.htslib.org/

- IGV:
  https://igv.org/

- Bioconda:
  https://bioconda.github.io/

- Docker:
  https://docs.docker.com/

## 15. Conclusion

This project demonstrates bioinformatics workflow
design, software environment development,
reproducibility, genetic data integration and
relational database design.

The version-pinned Docker environment was
successfully built and verified, providing the
software foundation for the proposed PacBio
Iso-Seq analysis.



## Clean-Clone Reproducibility Test

The GitHub repository was freshly cloned on December 6, 2026.
The project files were transferred to a separate test directory
on geneshark using WinSCP.

To reproduce the Docker build from the FORMBIO_PROJECT directory:

```bash
docker build --no-cache -t esther-formbio-isoseq:clean-test ./docker
```

### Verification Results

- All six project files retrieved successfully.
- All 13 Docker build steps completed successfully.
- Clean-test image ID: 1736fceff1e3.
- All planned software verification tests passed.
- Python 3.11.18, pandas 3.1.2 and IGV 2.19.9 confirmed.

The successful rebuild demonstrates that the submitted Dockerfile
can recreate the required software environment without relying
on cached build layers.

Detailed verification results are available in
[Docker Verification](documentation/Docker_Verification.md).

The complete project report is available in
[FormBio Final Report](documentation/FormBio_Final_Report.md).

### Reproducibility Limitations

No PacBio sequencing dataset was processed. The tests confirm
software installation and accessibility, not end-to-end
biological analysis. The IGV graphical interface was not tested,
and transitive software dependencies are not fully locked.
