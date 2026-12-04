seq = input().strip()
k = int(input())

best_kmer = ""
max_count = 0

# выбирает каждый k-мер
for i in range(len(seq) - k + 1):
    kmer = seq[i : i + k]
    count = 0

    for j in range(len(seq) - k + 1):
        if seq[j : j + k] == kmer:
            count += 1

    if count > max_count:
        max_count = count
        best_kmer = kmer

print(best_kmer, max_count)
