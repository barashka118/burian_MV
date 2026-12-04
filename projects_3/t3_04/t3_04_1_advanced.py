start = int(input())
end = int(input())
strand = input().strip()
p = int(input())

if strand == "+":
    print(p - start + 1)
else:
    print(end - p + 1)
