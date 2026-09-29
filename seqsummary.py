import sys
import os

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

print("Input file:", input_file)
print("Format:", file_format)
  