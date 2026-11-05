params.input_file = "SRR1552445.fastq.gz"

process unzipFastq {
    publishDir "results/unzipped", mode: 'copy'

    input:
    path gz_file

    output:
    path "*.fastq"

    script:
    """
    gzip -dc $gz_file > ${gz_file.baseName}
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
    fastqc $fastq_file
    """
}

workflow {
    input_gz = Channel.fromPath(params.input_file)

    unzipped_files = unzipFastq(input_gz)

    runFastQC(unzipped_files)
}
