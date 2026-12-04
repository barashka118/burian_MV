try1 = float(input())
try2 = float(input())
try3 = float(input())

if (try1 <= try2 <= try3) or (try3 <= try2 <= try1):
    print(try2)
elif (try2 <= try1 <= try3) or (try3 <= try1 <= try2):
    print(try1)
else:
    print(try3)