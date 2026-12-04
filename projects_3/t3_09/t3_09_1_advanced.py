seq = input()
seq_upper = seq.upper()

valid_count = (
    seq_upper.count("A")
    + seq_upper.count("C")
    + seq_upper.count("G")
    + seq_upper.count("T")
    + seq_upper.count("N")
)

if len(seq) == 0:
    print("пустая")
elif valid_count != len(seq):
    print("недопустимые символы")
elif seq_upper.count("N") > len(seq) / 2:
    print("низкое качество")
elif seq.islower():
    print("замаскирована")
else:
    print("OK")
