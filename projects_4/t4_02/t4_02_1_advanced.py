seq = input()
f = int(input())

tail = (len(seq) - (f - 1)) % 3
end_idx = len(seq) - tail
seq_end = seq[(f - 1) : end_idx]

if len(seq_end) == 0:
    print("NO")
else:
    for i in range(len(seq_end) - 3, -1, -3):
        print(seq_end[i : i + 3])
