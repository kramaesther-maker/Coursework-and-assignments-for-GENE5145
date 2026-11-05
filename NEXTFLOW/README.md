# GENE5145 — Nextflow Workflow

## Project Overview

This project demonstrates the development of a bioinformatics pipeline using Nextflow and Docker as part of GENE5145 coursework (Fall 2026).

The workflow performs FASTQ decompression, sequencing quality control, read alignment, and alignment file processing.

## Input Data

- **Sequencing data:** FASTQ files downloaded from [Zenodo](https://zenodo.org/records/4249555).
- **Reference genome:** Mouse chromosome 1 (mm39), downloaded from the UCSC Genome Browser.
- **Reference indexing:** BWA.

## Workflow Processes

1. **unzipFastq:** Decompresses FASTQ files using gzip.
2. **runFastQC:** Performs sequencing quality control using FastQC.
3. **runBWA:** Aligns sequencing reads to mouse chromosome 1 using BWA.
4. **runSAMtools:** Converts SAM alignments into sorted BAM files and generates BAM indexes.

FastQC and BWA run as independent branches after FASTQ decompression. SAMtools processes the BWA alignment output.

## Software and Tools

- Nextflow
- Docker
- FastQC
- BWA
- SAMtools
- Linux (Geneshark server)

BWA and SAMtools are executed using the custom Docker image `image_krama:latest`.

## Running the Pipeline

Run the workflow using:

```bash
nextflow run main.nf -with-docker
```

The input FASTQ file, mouse chromosome 1 reference FASTA, and its five BWA index files must be available in the working directory.

## Project Files

- `main.nf` — Final four-process pipeline.
- `main_fastqc.nf` — Independent FastQC workflow.
- `main_step8_backup.nf` — Combined decompression and FastQC pipeline.
- `main_step13_backup.nf` — Three-process pipeline with BWA alignment.

## Output Files

- `results/unzipped/` — Decompressed FASTQ files.
- `results/fastqc/` — FastQC HTML and ZIP reports.
- `results/alignment/` — SAM alignment files.
- `results/bam/` — Sorted BAM files and BAM indexes.

## Results

The four-process Nextflow pipeline executed successfully using Docker.

For sample `SRR1552445`, SAMtools reported:

- 1,000 primary reads.
- 185 primary mapped reads.
- 18.50% primary mapping rate.

Because alignment was performed against chromosome 1 only, and BWA is not splice-aware, the results demonstrate successful workflow execution rather than comprehensive RNA-seq analysis.
