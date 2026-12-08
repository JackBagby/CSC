DNA_seq_1 = "AGCTTGACAACGCGCGCAGTCTAGGCTGCTTAACGAGGTCAGCTAGTGCGGATTTACACC"
DNA_seq_2 = "GACGTCGCCAGAGAggcataTAACGATAtgacacagagagagcaGAGACAAGT"
DNA_seq_3 = "cttgggtggattccccttaggttttaggccacggtttcttgatggatctttagcattattgccggtacccaccgagtccgttcaccgaaatgccggtaaa"

codon_lenth = 3


def print_codons(DNA_seq, codon_lenth):
    DNA_seq = DNA_seq.upper()
    print(DNA_seq)
    for i in range(0, len(DNA_seq), codon_lenth):
        if i+3 >= len(DNA_seq):
            break
        print(DNA_seq[i :i + codon_lenth])

print_codons(DNA_seq_1, codon_lenth)
print_codons(DNA_seq_2, codon_lenth)
print_codons(DNA_seq_3, codon_lenth)