x = int(input())
point = 1 + x // 11
point *= 2
if x % 11 <= 6:
    point = point - 1
if x % 11 == 0:
    point = point - 1
print(point)
