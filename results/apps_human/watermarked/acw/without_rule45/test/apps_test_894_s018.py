a, b = input().split()
x = int(a)
y = int(b)
if 0 < x and y > 0:
    print(0, y + x, y + x, 0)
elif 0 < x and y < 0:
    print(0, -(abs(y) + x), (abs(y) + x), 0)
elif 0 > x and y > 0:
    print(-(y + abs(x)), 0, 0, (y + abs(x)))
elif 0 > x and y < 0:
    print(y + x, 0, 0, y + x)

