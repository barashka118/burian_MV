limit = int(input())
line = input()

curr = 0
count = 0

while line != 'done':
    frag = int(line)
    if frag <= curr:
        curr -= frag
    else:
        count += 1
        curr = limit - frag
    line = input()

print(count)
