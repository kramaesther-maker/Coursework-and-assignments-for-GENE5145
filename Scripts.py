def volume_calc(radius):
      return (4 / 3) * pi * radius **3

def compound_interest (principal, time, interest):
  n=12
  return principal * (1+ interest / n) ** n * time

def gc_content(sequence):
    return (sequence.count('G') + sequence.count('C')) / len(sequence)

def dna_to_rna(sequence):
    return sequence.replace('T', 'U')

def reverse_complement(sequence):
    complement = sequence.translate(str.maketrans('ATCG', 'TAGC'))
    return complement[::-1]

def generate_primers(sequence, primer_length):
    forward_primer = sequence[:primer_length]
    reverse_primer = sequence[-primer_length:]
    return forward_primer, reverse_primer