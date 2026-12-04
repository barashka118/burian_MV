namber = int(input())
cell = '#' * (namber // 5)
point = '.' * (20 - (namber//5))
print(f'[{cell}{point }] {namber:>3}%')