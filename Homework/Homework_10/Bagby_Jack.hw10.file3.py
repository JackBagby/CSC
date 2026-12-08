import random
bp_dict = {1: 'A', 2: 'T', 3: 'C', 4: 'G'}

seq_length = 1000

rand_bp_str = ""
for i in range(0, seq_length):
    rand_num = random.randint(1, 4);
    rand_bp_str += bp_dict[rand_num]

print(rand_bp_str)
for i in range(1, 5):
    print(f"{bp_dict[i]}: {round(100 * rand_bp_str.count(bp_dict[i]) / seq_length, 2)}%")
