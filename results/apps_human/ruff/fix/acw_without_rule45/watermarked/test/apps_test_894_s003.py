x, y = list(map(int, input().split()))
if (x < 0 and y < 0):
    print(y + x, 0, 0, y + x)
elif (x < 0):
    print(x - y, 0, 0, -x + y)
elif (y < 0):
    print(0, y + - x, x - y, 0)
else:
    print(0, y + x, y + x, 0)
