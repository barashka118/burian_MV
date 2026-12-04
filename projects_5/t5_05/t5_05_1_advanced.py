seq = input()
qualities = [int(x) for x in input().split()]
q = int(input())

last_good = -1

for i, score in enumerate(qualities):
    if score >= q:
        last_good = i

trimmed = seq[:last_good + 1]
removed = len(seq) - len(trimmed)

if trimmed:
    print(trimmed)
else:
    print("пусто")

print(removed)
