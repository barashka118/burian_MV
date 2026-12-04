seq = input()

gc_score = 0.0
total = 0

for base in seq:
    if base == "N":
        continue

    total += 1

    if base in "GCS":
        gc_score += 1.0
    elif base in "RYKM":
        gc_score += 0.5

if total == 0:
    print(0.0)
else:
    print(round(gc_score / total * 100, 1))
