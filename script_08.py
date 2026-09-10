import sys

filename = sys.argv[1]

with open(filename, 'r') as file:
    lines = file.readlines()

types = {}

for line in lines:
    if line.startswith('#'):
        continue

    columns = line.strip().split('\t')
    variant_type = columns[6]

    if variant_type not in types:
        types[variant_type] = 1
    else:
        types[variant_type] += 1

print(types)
