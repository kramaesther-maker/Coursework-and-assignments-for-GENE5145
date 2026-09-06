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
    For coolab part 2
    def transcribe(sequence):
    return sequence.replace('T', 'U')
    ef gc_content(sequence):
  gc = 0

  for base in sequence:
      if base =="C" or base =="G":
       gc = gc + 1
  return gc / len(sequence)
  def mutation_counter(seq1,seq2):
    mutations = 0

    for i in range(len(seq1)):
        if seq1[i] != seq2[i]:
            mutations = mutations + 1

    return mutations
    def mismatch_prop(seq1, seq2):
    mismatches = 0

    for i in range(len(seq1)):
        if seq1[i] != seq2[i]:
            mismatches = mismatches + 1

    return mismatches / len(seq1)
    def perc_id(seq1, seq2):
    matches = 0

    for i in range(len(seq1)):
        if seq1[i] == seq2[i]:
            matches = matches + 1

    return matches / len(seq1)
    def codons(seq):
    rna = seq.replace('T', 'U')

    for i in range(0, len(rna), 3):
        def atomic_mass(prot_seq):
    total_mass = 0
    
    for aa in prot_seq:
        total_mass += float(mass[aa])
        
    return total_mass
    def translate(dna):
    protein = ''
    i = 0
    
    while i < len(dna):
        codon = dna[i:i+3]
        protein += code[codon]
        i += 3
        
    return protein
    def reverse_complement(seq):
    complement = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}
    return ''.join(complement[base] for base in seq[::-1])
    def primers(seq, k):

    # Step 1: Forward
    forward = seq[0:k]

    # Step 2: Reverse
    reverse = seq[::-1]

    # Step 3: Reverse complement
    rev_comp = {
        'A': 'T',
        'T': 'A',
        'C': 'G',
        'G': 'C'
    }

    reverse_comp = ''

    for base in reverse:
        reverse_comp += rev_comp[base]

    reverse_comp = reverse_comp[0:k]

    return forward, reverse_comp