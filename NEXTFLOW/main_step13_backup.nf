
params.input_file = "SRR1552445.fastq.gz"
params.reference = "chr1.fa"

process unzipFastq {
    publishDir "results/unzipped", mode: 'copy'

    input:
    path gz_file

    output:
    path "*.fastq"

    script:
    """
    gzip -dc ${gz_file} > ${gz_file.baseName}
    """
}

process runFastQC {
    publishDir "results/fastqc", mode: 'copy'

    input:
    path fastq_file

    output:
    path "*_fastqc.html"
    path "*_fastqc.zip"

    script:
    """
    fastqc ${fastq_file}
    """
}

process runBWA {
    publishDir "results/alignment", mode: 'copy'

    container 'image_krama:latest'

    input:
    path fastq_file
    path reference_files

    output:
    path "*.sam"

    script:
    """
    bwa mem chr1.fa ${fastq_file} > ${fastq_file.baseName}.sam
    """
}

workflow {
    input_gz = Channel.fromPath(params.input_file)

    reference_files = Channel.fromPath([
        params.reference,
        "${params.reference}.amb",
        "${params.reference}.ann",
        "${params.reference}.bwt",
        "${params.reference}.pac",
        "${params.reference}.sa"
    ]).collect()

    unzipped_files = unzipFastq(input_gz)

    runFastQC(unzipped_files)

    runBWA(unzipped_files, reference_files)
}

