sequences = input().split()
i = int(input())
j = int(input())

if i <= j:
    part = sequences[i - 1 : j]
else:
    part = sequences[j - 1 : i][::-1]

print(*part)
