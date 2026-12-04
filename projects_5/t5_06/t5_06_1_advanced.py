sequences = input().split()

lengths = sorted(len(seq) for seq in sequences)
n = len(lengths)
mid = n // 2

if n % 2 == 1:
    print(lengths[mid])
else:
    print((lengths[mid - 1] + lengths[mid]) / 2)
