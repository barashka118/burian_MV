length = int(input())
shift = int(input())
availble = length - shift
codons = availble // 3
remainder = availble % 3
print(codons)
print(remainder)