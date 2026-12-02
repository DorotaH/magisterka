x, y = [int(x) for x in input().split()]
if y * x > 0:
    if x < 0:
        print(y + x, 0, 0, y + x)
    else:
        print(0, y + x, y + x, 0)
elif x < 0:
    print(x - y, 0, 0, y - x)
else:
    print(0, y - x, x - y, 0)
