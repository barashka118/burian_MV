well = input()

if len(well) != 3:
    print("неверная длина")
elif not ("A" <= well[0] <= "H"):
    print("неверный ряд")
elif not (well[1:].isdigit() and 1 <= int(well[1:]) <= 12):
    print("неверный столбец")
else:
    row_index = ord(well[0]) - ord("A")
    col = int(well[1:])
    print(row_index * 12 + col)
