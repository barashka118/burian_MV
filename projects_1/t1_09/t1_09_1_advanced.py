h = int(input())
m = int(input())
d = int(input())
total_minutes = h * 60 + m + d
total_minutes %= 1440
end_h = total_minutes // 60
end_m = total_minutes % 60
print(end_h, end_m)