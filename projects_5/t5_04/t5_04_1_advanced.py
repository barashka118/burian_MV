_, s1, e1 = input().split()
_, s2, e2 = input().split()

start1, end1 = int(s1), int(e1)
start2, end2 = int(s2), int(e2)

if start1 > end1:
    start1, end1 = end1, start1

if start2 > end2:
    start2, end2 = end2, start2

common_start = max(start1, start2)
common_end = min(end1, end2)

overlap = max(0, common_end - common_start + 1)
print(overlap)
