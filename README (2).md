# Docker Variant Calling Environment

## Overview
This project contains a Dockerfile that creates a Linux-based environment for genomic variant-calling workflows.

The Docker image uses Ubuntu 24.04 and installs three bioinformatics tools:

- **BWA:** Aligns sequencing reads to a reference genome.
- **SAMtools:** Processes, sorts, and indexes alignment files.
- **BCFtools:** Supports variant calling and manipulation of VCF files.

## Building the Docker Image

```bash
docker build -t variant-calling:v1 .
```

## Running the Docker Container

```bash
docker run --rm -it variant-calling:v1
```

## Checking Installed Tools

```bash
docker run --rm variant-calling:v1 bash -c 'command -v bwa && command -v samtools && command -v bcftools'
```

## Testing

The Docker image was successfully built and tested on the geneshark server. All three bioinformatics tools were found inside the container.

## Purpose

This project demonstrates how Docker can provide a reproducible software environment for genomic data analysis. It provides the tools needed to develop a basic variant-calling workflow, but does not itself execute a complete variant-calling pipeline.
