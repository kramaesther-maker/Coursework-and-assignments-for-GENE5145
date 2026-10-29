# Docker Variant Calling Environment

## Overview
This project creates a Docker image named `image_krama` using Ubuntu 24.04.

## Installed Bioinformatics Tools
- BWA: Sequence alignment
- SAMtools: Alignment file processing
- BCFtools: Variant calling and VCF processing

## Build the Docker Image
docker build -t image_krama .

## Run the Container
docker run --rm -it image_krama

## Verify Installed Tools
docker run --rm image_krama bash -c 'command -v bwa && command -v samtools && command -v bcftools'

## Testing
The image was successfully built and tested on the geneshark server.

Image name: image_krama:latest

Verified tool locations:
- /usr/bin/bwa
- /usr/bin/samtools
- /usr/bin/bcftools

## Purpose
This Docker image provides a reproducible environment containing bioinformatics tools used in genomic variant-calling workflows.
