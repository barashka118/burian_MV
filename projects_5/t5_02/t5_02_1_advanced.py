sequences = input().split()
k = int(input())

n = len(sequences)
result = []

for i in range(n):
    old_index = (i - k) % n
    result.append(sequences[old_index])

print(*result)
