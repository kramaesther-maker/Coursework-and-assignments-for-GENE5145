with open('human_genes.fasta', 'r') as file:
    lines = file.readlines()

genes = {}
gene_name = ""

for line in lines:
    line = line.strip()

    if line.startswith('>'):
        gene_name = line[1:].split()[0]
        genes[gene_name] = ""
    else:
        genes[gene_name] += line

with open('gc_report.txt', 'w') as file:
    for gene, sequence in genes.items():
        gc_count = sequence.count('G') + sequence.count('C')
        gc_percent = (gc_count / len(sequence)) * 100
        file.write(f"{gene}\t{gc_percent:.1f}\n")
