threshold = float(input())

s0 = input()
s1 = input()
s2 = input()

m0 = float(s0) if s0 else None
m1 = float(s1) if s1 else None
m2 = float(s2) if s2 else None

# Ищем первый подходящий цикл по порядку: 0 -> 1 -> 2
cycle = None

if m0 is not None and m0 > threshold:
    cycle = 0
elif m1 is not None and m1 > threshold:
    cycle = 1
elif m2 is not None and m2 > threshold:
    cycle = 2

if cycle is None:
    print("нет сигнала")
else:
    print(cycle)
