num = int(input())

if num == 0:
    print(0)
else:
    result = ''
    while num > 0:
        result = str(num % 2) + result
        num = num // 2
    print(result)
