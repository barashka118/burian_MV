seqs = input().split()
bases = "ACGT"
consensus = []

for col in zip(*seqs):
    counts = [col.count(b) for b in bases]
    max_count = max(counts)

    if max_count == 0:
        consensus.append("-")
    elif counts.count(max_count) > 1:
        consensus.append("N")
    else:
        best_index = counts.index(max_count)
        consensus.append(bases[best_index])

print("".join(consensus))
