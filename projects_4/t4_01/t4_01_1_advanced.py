seq = input()

current_char = ""
count = 0
result = ""

for char in seq:
    if char == current_char:
        count += 1
    else:
        if count > 0:
            result += f"{current_char}{count}"
        current_char = char
        count = 1

result += f"{current_char}{count}"

print(result)
