s = input()
t = input()

diffs = 0
for a, b in zip(s[::-1], t[::-1]):
    if a != b:
        diffs += 1

print(diffs)
