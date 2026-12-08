BRAC2_seq = "gggtgcgacgattcattgttttcggacaag"

g_pos = 0
t_pos = 0

for i in range(0, 3):
    g_pos = BRAC2_seq.find("g", g_pos + 1)
    t_pos = BRAC2_seq.find("t", t_pos + 1)

BRAC2_list = list(BRAC2_seq)

BRAC2_list[g_pos] = "a"
BRAC2_list[t_pos] = ""

BRAC2_seq = "".join(BRAC2_list)
print(BRAC2_seq)