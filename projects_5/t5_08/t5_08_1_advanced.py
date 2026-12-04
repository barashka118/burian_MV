n = int(input())
names = []
matrix = []

for _ in range(n):
    header = input()
    names.append(header[1:])  # Убираем символ '>' в начале
    seq = input()
    row = [seq.count(base) for base in "ACGT"]
    matrix.append(row)


col_sums = [sum(col) for col in zip(*matrix)]


mean_rounded = [round(s / n, 2) for s in col_sums]
print(*mean_rounded)


best_name = names
min_dist = None

for name, row in zip(names, matrix):
    dist = sum(abs(n * x - s) for x, s in zip(row, col_sums))
    if min_dist is None or dist < min_dist:
        min_dist = dist
        best_name = name

print(best_name)
