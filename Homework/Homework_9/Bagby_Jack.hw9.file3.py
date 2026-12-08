
BRAC2 = "gggtgcgacg attcattgtt ttcggacaag tggataggca accactaccg gtggattgtc"

A = 0
T = 0 
C = 0 
G = 0

BRAC2 = BRAC2.replace(" ", "")
for base in BRAC2:
    if base == "a":
        A += 1
    elif base == "t":
        T += 1
    elif base == "c":
        C += 1
    else:
        G += 1

print(BRAC2)
print(f"BRAC2 is {round(100 * A / len(BRAC2), 2)}% A's, {round(100 * T / len(BRAC2), 2)}% T's, {round(100 * C / len(BRAC2), 2)}% C's, and {round(100 * G / len(BRAC2), 2)}% G's.")