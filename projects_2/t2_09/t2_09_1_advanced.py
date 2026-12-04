header = input().strip()
seq = input().strip()

seq = seq.upper()

#Разбираем строку описания
body = header.removeprefix(">") # Убираем знак ">" в начале
parts = body.split(maxsplit=1)
seq_id = parts[0] # идентификатор

length = len(seq)

gc_count = seq.count("G") + seq.count("C")
gc_percent = (gc_count / length) * 100

# Выделяем третьи позиции кодонов с помощью среза [2::3]
seq3 = seq[2::3]
gc3_count = seq3.count("G") + seq3.count("C")
gc3_percent = (gc3_count / len(seq3)) * 100


print(f"{seq_id}\t{length}\t{gc_percent:.1f}\t{gc3_percent:.1f}")