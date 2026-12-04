length = int(input())
g = int(input())
c = int(input())
n = int(input())
defined_nucleotides = length - n

# Вычисление GC-состава в процентах
gc_content = ((g + c) / defined_nucleotides) * 100

print(f"{gc_content:.1f}")