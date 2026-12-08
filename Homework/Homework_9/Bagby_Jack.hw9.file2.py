DNA_seq = "GACGTCGCCAGAGAggcataTAACGATAtgacacagagagagcaGAGACAAGT"
DNA_seq = DNA_seq.upper()

target_seq = "AGAG"

first_index = DNA_seq.find(target_seq)

last_index = DNA_seq.rfind(target_seq)
gap = last_index - first_index - len(target_seq)

print(f"The number of base pairs between the first and last instance of the target sequence\n{target_seq} is: {gap}")