seq1 = input()
seq2 = input()

transitions = 0
transversions = 0

for i in range(len(seq1)):
    a = seq1[i]
    b = seq2[i]

    # Пропускаем позиции с N или без замен
    if a == "N" or b == "N" or a == b:
        continue

    if (a in "AG" and b in "AG") or (a in "CT" and b in "CT"):
        transitions += 1
    else:
        transversions += 1

if transversions == 0:
    print("NA")
else:
    print(round(transitions / transversions, 2))
