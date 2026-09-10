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

print(genes)
