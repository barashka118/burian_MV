seq = input().strip().lower()
swq = seq.replace('a', 'T').replace('t', 'A').replace('c', 'G').replace('g', 'C')

print(swq[::-1])