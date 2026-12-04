seq = input()
i = int(input())
j = int(input())
subsequence = seq[:j] + seq[i-1:j+1] + seq[j+1:]
print(subsequence)