with open('variants.tsv', 'r') as file:
    lines = file.readlines()

chromosomes = {}

for line in lines:
    if line.startswith('#'):
        continue

    columns = line.strip().split('\t')
    chrom = columns[0]

    if chrom not in chromosomes:
        chromosomes[chrom] = 1
    else:
        chromosomes[chrom] += 1

print(chromosomes)
