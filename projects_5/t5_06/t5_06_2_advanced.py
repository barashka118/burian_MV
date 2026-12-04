n = int(input())
records = []

for _ in range(n):
    name, seq = input().split()
    gc = (seq.count("G") + seq.count("C")) / len(seq)
    records.append((-gc, name))

records.sort()

names = [name for _, name in records]
print(*names)
