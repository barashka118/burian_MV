length = int(input())
g = int(input())
c = int(input())
at_count = length - (g + c)
at_percentage = (at_count / length) * 100
print(round(at_percentage, 1))
print(at_percentage > 60)