sequences = input().split()

seen = []
duplicates = []

for seq in sequences:
    if seq in seen:
        if seq not in duplicates:
            duplicates.append(seq)
    else:
        seen.append(seq)

if duplicates:
    print(*duplicates)
else:
    print("нет")