import random

dna_seq = "GGCGATGCTAGTCGCGTAGTCTAAGCTGTCGAGAATTCGGATGTCATGA"

base_pairs: list = ["A", "T", "C", "G"]

def insertion(dna_seq):
    global base_pairs
    index = random.randint(0, len(dna_seq))
    base_pair = random.choice(base_pairs)
    dna_seq = dna_seq[:index] + base_pair + dna_seq[index:]
    return dna_seq

def deletion(dna_seq):
    global base_pairs
    index = random.randint(0, len(dna_seq) - 1)
    dna_seq = dna_seq[:index] + dna_seq[index + 1:]
    return dna_seq

def substitution(dna_seq):
    global base_pairs
    index = random.randint(0, len(dna_seq) - 1)
    base_pair = random.choice(base_pairs)
    dna_seq = dna_seq[:index] + base_pair + dna_seq[index + 1:]
    return dna_seq

type_mutation = [insertion, deletion, substitution]

for i in range(3):
    print(dna_seq)
    dna_seq = random.choice(type_mutation)(dna_seq)

print(dna_seq)





