import sys
import os
import gzip
import sys
import os


def parse_fasta(file):
    sequence_count = 0
    total_length = 0
    gc_count = 0
    n_count = 0

    for line in file:
        line = line.strip()

        if line.startswith(">"):
            sequence_count += 1
        elif line:
            sequence = line.upper()
            total_length += len(sequence)
            gc_count += sequence.count("G") + sequence.count("C")
            n_count += sequence.count("N")

    if total_length > 0:
        gc_fraction = gc_count / total_length
        n_fraction = n_count / total_length
    else:
        gc_fraction = 0
        n_fraction = 0

    return {
        "sequence_count": sequence_count,
        "total_length": total_length,
        "gc_fraction": gc_fraction,
        "n_fraction": n_fraction
    }


input_file = sys.argv[1]

file_name = input_file.lower()

if file_name.endswith(".gz"):
    file_name = file_name[:-3]

extension = os.path.splitext(file_name)[1]

if extension in [".fa", ".fasta"]:
    file_format = "FASTA"
elif extension in [".fq", ".fastq"]:
    file_format = "FASTQ"
elif extension == ".vcf":
    file_format = "VCF"
elif extension == ".bed":
    file_format = "BED"
else:
    print("Error: unknown file extension")
    sys.exit(1)

if input_file.lower().endswith(".gz"):
    file = gzip.open(input_file, "rt")
else:
    file = open(input_file, "r")

if file_format == "FASTA":
    summary = parse_fasta(file)
    print(summary)

file.close()
