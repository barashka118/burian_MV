motif = input()

line_num = 0
answer = 0

while True:
    read = input()
    if read == "done":
        break

    line_num += 1

    # Пропускаем бракованные строки с N или если есть ответ
    if answer != 0 or "N" in read:
        continue

    if motif in read:
        answer = line_num

print(answer)

