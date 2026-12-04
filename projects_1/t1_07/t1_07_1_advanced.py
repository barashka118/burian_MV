import math

measured = float(input())
nominal = float(input())
percent = float(input())
floor = float(input())
result = math.isclose(measured, nominal, rel_tol=percent / 100, abs_tol=floor)
print(result)