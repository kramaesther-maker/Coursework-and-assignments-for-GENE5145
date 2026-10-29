
FROM ubuntu:24.04

# Install bioinformatics tools
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    bwa \
    samtools \
    bcftools \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /data

# Default command
CMD ["/bin/bash"]
