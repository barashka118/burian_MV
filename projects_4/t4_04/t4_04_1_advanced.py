seq = input()

answer = "NO"
start = -1

# 1. Ищем первое вхождение старт-кодона ATG
for i in range(len(seq) - 2):
    if seq[i : i + 3] == "ATG":
        start = i
        break

# 2. Если ATG найден, читаем тройками с шагом 3 до стоп-кодона
if start != -1:
    count = 0
    for i in range(start, len(seq) - 2, 3):
        codon = seq[i : i + 3]
        if codon in ("TAA", "TAG", "TGA"):
            answer = count
            break
        count += 1

print(answer)
