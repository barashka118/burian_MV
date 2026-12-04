import math

c0 = float(input())
n = float(input())
k = float(input())
target = float(input())
c_final = c0 / (k ** n)
print(math.isclose(c_final, target, rel_tol=1e-6))