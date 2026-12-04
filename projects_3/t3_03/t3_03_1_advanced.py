seq = input()
threshold = float(input())

GS = seq.count('G') + seq.count('C')
rich = len(seq)!=0 and (threshold < (GS/len(seq) * 100))
print(rich)