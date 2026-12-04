seq = input()

skew = 0
min_skew = 0
min_len = 0

for i in range(1, len(seq) + 1):
    base = seq[i - 1]

    if base == "G":
        skew += 1
    elif base == "C":
        skew -= 1

    if skew < min_skew:
        min_skew = skew
        min_len = i

print(min_len)
