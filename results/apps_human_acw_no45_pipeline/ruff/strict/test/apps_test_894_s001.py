x, y = [int(x) for x in input().split()]
if y * x > 0:
    if 0 > x:
        print(y + x, 0, 0, y + x)
    else:
        print(0, y + x, y + x, 0)
elif 0 > x:
    print(x - y, 0, 0, y - x)
else:
    print(0, y - x, x - y, 0)
