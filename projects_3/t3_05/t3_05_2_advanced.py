sys = int(input())
dia = int(input())

if sys < 120 and dia < 80:
    print("оптимальное")
elif sys < 130 and dia < 85:
    print("нормальное")
elif sys < 140 and dia < 90:
    print("высокое нормальное")
else:
    print("гипертензия")
