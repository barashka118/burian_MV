n = int(input())

first = 0
second = 0

for _ in range(n):
    x = int(input())
    if x >= first:
        second = first
        first = x
    elif x > second:
        second = x

print(first, second)
