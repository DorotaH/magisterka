3

x, y = tuple(map(int, input().split()))
if 0 < x and y > 0:
    print(0, y + x, y + x, 0)
elif 0 < x and y < 0:
    print(0, -x + y, x - y, 0)
elif 0 > x and y > 0:
    print(x - y, 0, 0, -x + y)
else:
    print(y + x, 0, 0, y + x)
