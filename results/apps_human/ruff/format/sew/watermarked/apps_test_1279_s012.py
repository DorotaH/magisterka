n, m = list(map(int, input().split()))
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
x = y = 0
for c in a:
    if not c % 2 == 0:
        y += 1
    else:
        x += 1
x1 = y1 = 0
for c in b:
    if not c % 2 == 0:
        y1 += 1
    else:
        x1 += 1
print(min(x, y1) + min(y, x1))
