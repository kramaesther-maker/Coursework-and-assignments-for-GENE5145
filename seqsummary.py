import sys
import os
import gzip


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


def parse_fastq(file):
    read_count = 0
    total_length = 0
    total_quality = 0
    total_quality_bases = 0

    while True:
        header = file.readline()

        if not header:
            break

        sequence = file.readline().strip()
        plus = file.readline()
        quality = file.readline().strip()

        read_count += 1
        total_length += len(sequence)

        for character in quality:
            total_quality += ord(character) - 33
            total_quality_bases += 1

    if read_count > 0:
        mean_read_length = total_length / read_count
    else:
        mean_read_length = 0

    if total_quality_bases > 0:
        mean_base_quality = total_quality / total_quality_bases
    else:
        mean_base_quality = 0


    return {
        "read_count": read_count,
        "mean_read_length": mean_read_length,
        "mean_base_quality": mean_base_quality
    }

def parse_vcf(file):
    variant_count = 0
    snv_count = 0
    indel_count = 0
    transitions = 0
    transversions = 0

    for line in file:
        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        if len(fields) < 5:
            continue

        ref = fields[3]
        alt = fields[4]

        variant_count += 1

        if len(ref) == 1 and len(alt) == 1:
            snv_count += 1

            change = ref.upper() + alt.upper()

            if change in ["AG", "GA", "CT", "TC"]:
                transitions += 1
            else:
                transversions += 1
        else:
            indel_count += 1

    if transversions > 0:
        ts_tv_ratio = transitions / transversions
    else:
        ts_tv_ratio = 0

    return {
        "variant_count": variant_count,
        "snv_count": snv_count,
        "indel_count": indel_count,
        "transition_transversion_ratio": ts_tv_ratio
    }

def parse_bed(file):
    interval_count = 0
    total_bases = 0

    for line in file:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        fields = line.split("\t")

        if len(fields) < 3:
            continue

        start = int(fields[1])
        end = int(fields[2])

        interval_count += 1
        total_bases += end - start

    return {
        "interval_count": interval_count,
        "total_bases_covered": total_bases
    }


if len(sys.argv) < 2:
    print("Usage: python seqsummary.py <input_file>")
    sys.exit(1)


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
elif file_format == "FASTQ":
    summary = parse_fastq(file)
elif file_format == "VCF":
    summary = parse_vcf(file)
elif file_format == "BED":
    summary = parse_bed(file)

print(f"{'Metric':<30}Value")

for key, value in summary.items():
    print(f"{key:<30}{value}")

file.close()
