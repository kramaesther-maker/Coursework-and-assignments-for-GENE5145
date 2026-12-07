# Question 3: Docker Build and Verification Report

Author: Esther Krama
Project: FormBio
Date: December 5, 2026

## 1. Objective

Create a reproducible Docker environment containing
the software required for the proposed PacBio
Iso-Seq RNA sequencing workflow.

## 2. Docker Image Information

- Image name: esther-formbio-isoseq
- Image tag: 2.0
- Image ID: 8ff80ea96bad
- Disk usage: 13.6 GB
- Build status: Successful
- Build steps completed: 13/13
- Number of pinned software packages: 13
- Platform: Linux x86_64

## 3. Base Image

The Miniforge base image was selected because it
provides Conda package management and supports
bioinformatics software from Bioconda and conda-forge.

The base image was pinned using the following digest:

condaforge/miniforge3@sha256:006e761a6dcdb6e19e885c54616cad054c960a1191ce92fdf6fbbb9b34e9a279

Pinning the digest prevents changes to the latest
tag from affecting the selected base image.

## 4. Environment Configuration

Four separate Conda environments were created:

- pacbio: Sequencing, alignment and count processing.
- sqanti: Transcript classification and quality control.
- rnaseq: Statistical analysis and visualization.
- visualization: Genome visualization.

Separate environments were selected instead of a
single environment to reduce potential dependency
conflicts between PacBio, Python, R and Java-based
software.

Strict Conda channel priority was used to improve
dependency resolution consistency.

## 5. Software Verification Results

| Software | Pinned Version | Verification Method | Result |
|---|---|---|---|
| CCS (pbccs) | 6.4.0 | Version check | Passed |
| Lima | 26.2.1 | Version check | Passed |
| Iso-Seq | 26.2.0 | Version check | Passed |
| pbmm2 | 26.2.99 | Version check | Passed |
| SAMtools | 1.25 | Version check | Passed |
| SQANTI3 | 6.1 | Help command | Passed |
| R | 4.5.3 | Rscript execution | Passed |
| DESeq2 | 1.50.2 | R library loading | Passed |
| IsoformSwitchAnalyzeR | 2.12.0 | R library loading | Passed |
| ggplot2 | 4.0.5 | R library loading | Passed |
| Python | 3.11.18 | Execution and version check | Passed |
| pandas | 3.1.2 | Import and version check | Passed |
| IGV | 2.19.9 | Package installation check | Confirmed |

## 6. Build and Verification Commands

### Build the Docker image

```bash
docker build -t esther-formbio-isoseq:2.0 ~/FORMBIO_PROJECT/docker/
```

### Verify PacBio tools

```bash
docker run --rm esther-formbio-isoseq:2.0 bash -c 'ccs --version && lima --version && isoseq --version && pbmm2 --version && samtools --version'
```

### Verify SQANTI3

```bash
docker run --rm esther-formbio-isoseq:2.0 conda run -n sqanti sqanti3_qc.py --help
```

### Verify R packages

```bash
docker run --rm esther-formbio-isoseq:2.0 conda run -n rnaseq Rscript -e 'library(DESeq2); library(IsoformSwitchAnalyzeR); library(ggplot2); print("All R packages loaded successfully")'
```

### Verify Python and pandas

```bash
docker run --rm esther-formbio-isoseq:2.0 python -c 'import sys; import pandas as pd; print("Python:", sys.version); print("Pandas:", pd.__version__)'
```

### Verify IGV installation

```bash
docker run --rm esther-formbio-isoseq:2.0 conda list -n visualization igv
```

### Inspect Docker images

```bash
docker images esther-formbio-isoseq
```

## 7. Comparison of Docker Image Versions

| Feature | Version 1.0 | Version 2.0 |
|---|---|---|
| Image ID | 65e5b8acaef0 | 8ff80ea96bad |
| Disk usage | 13.6 GB | 13.6 GB |
| Base image pinned | No | Yes |
| All primary package versions pinned | No | Yes |
| Separate Conda environments | 4 | 4 |
| Build status | Successful | Successful |
| Documentation | Basic | Improved |

Version 1.0 was initially built to establish software
compatibility. The installed package versions were
then retrieved and used to create version 2.0.

Version 2.0 successfully rebuilt with the pinned
versions and passed all planned verification checks.

## 8. Results and Interpretation

The Docker build completed all 13 build steps
successfully. Twelve software components passed
execution, import or package-loading checks, and
IGV installation was confirmed.

The results demonstrate that the required software
can be installed together in one Docker image using
separate Conda environments.

Pinning the base image and primary package versions
improved reproducibility without increasing the
reported image disk usage.

Version 2.0 was selected as the final submission
version.

## 9. Limitations and Future Improvements

- An actual RNA sequencing dataset was not analyzed
  because the proposed workflow is a thought exercise.

- Software verification does not establish the
  accuracy of biological results or demonstrate
  end-to-end workflow performance.

- IGV installation was confirmed, but its graphical
  interface was not launched on the remote server.

- Primary package versions are pinned, but transitive
  dependencies are not fully locked. Explicit Conda
  environment specifications could further improve
  reproducibility.

- The image requires approximately 13.6 GB of disk
  space. A future implementation could evaluate
  smaller images or separate containers.

- Future testing could use a small public PacBio
  Iso-Seq dataset to evaluate workflow performance,
  transcript identification and expression analysis.

## 10. Conclusion

The version-pinned Docker image was successfully
built and verified. The required software is
available for the proposed PacBio Iso-Seq workflow.

The revised Dockerfile improves reproducibility,
documentation and dependency management compared
with the initial implementation.



## Clean-Clone Reproducibility Verification

### Test Date
December 6, 2026

### Method

A fresh copy of the GitHub repository was cloned using GitHub
Desktop and transferred to a separate directory on geneshark
using WinSCP.

The Docker image was rebuilt without using cached build layers
to verify that the submitted Dockerfile could independently
recreate the required software environment.

### Build Command

```bash
docker build --no-cache -t esther-formbio-isoseq:clean-test ~/FORMBIO_CLEAN_TEST/docker/
```

### Build Results

- Image tag: esther-formbio-isoseq:clean-test
- Image ID: 1736fceff1e3
- Build steps completed: 13/13
- Build cache: Disabled
- Build status: Successful
- All six submitted project files were retrieved successfully.

### Software Verification Results

| Software or Component | Verification Method | Status |
|---|---|---|
| CCS | Version command | Passed |
| Lima | Version command | Passed |
| Iso-Seq | Version command | Passed |
| pbmm2 | Version command | Passed |
| SAMtools | Version command | Passed |
| SQANTI3 | Help command | Passed |
| DESeq2 | R library loading | Passed |
| IsoformSwitchAnalyzeR | R library loading | Passed |
| ggplot2 | R library loading | Passed |
| Python 3.11.18 | Version check | Passed |
| pandas 3.1.2 | Import and version check | Passed |
| IGV 2.19.9 | Installation and version check | Passed |

### Interpretation

The successful rebuild and software verification demonstrate
that the submitted Dockerfile can recreate the required
software environment from a fresh GitHub clone without relying
on previously cached build layers.

### Limitations

The verification confirms software installation and accessibility,
rather than end-to-end biological analysis. No PacBio sequencing
dataset was processed, and the IGV graphical interface was not
tested.

Although the primary software versions and base image are pinned,
all transitive dependencies have not been independently locked.

### Conclusion

The clean-clone Docker build and all planned software verification
tests were completed successfully, providing evidence of software
environment reproducibility.
