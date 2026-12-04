sequences = input().split()
commands = input().split()

skipped = 0

for cmd in commands:
    action = cmd[0]
    seq = cmd[1:]

    if action == "+":
        sequences.append(seq)
    elif action == "-":
        if seq in sequences:
            sequences.remove(seq)
        else:
            skipped += 1

if sequences:
    print(*sequences)
else:
    print("нет")

print(skipped)