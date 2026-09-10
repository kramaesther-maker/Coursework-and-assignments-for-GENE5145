with open('variants.tsv', 'r') as file:
    lines = file.readlines()

count = 0

for line in lines:
    if line.startswith('#'):
        continue
    count += 1

print("Number of variants:", count)
