signal = float(input())
bg_str = input()

bg = float(bg_str or 0.05)

print(round(signal - bg, 3))
