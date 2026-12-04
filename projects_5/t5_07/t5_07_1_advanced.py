s1 = input()
s2 = input()
k = int(input())

windows1 = [s1[i : i + k] for i in range(len(s1) - k + 1)]
windows2 = [s2[j : j + k] for j in range(len(s2) - k + 1)]

pairs = [(w1, w2) for w1 in windows1 for w2 in windows2 if w1 == w2]

print(len(pairs))
