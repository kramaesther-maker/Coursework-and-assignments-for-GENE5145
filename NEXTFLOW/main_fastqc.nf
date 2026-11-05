params.input_file = "SRR1552445.fastq.gz"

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
    Channel.fromPath(params.input_file)
        .set { input_fastq }

    runFastQC(input_fastq)
}
