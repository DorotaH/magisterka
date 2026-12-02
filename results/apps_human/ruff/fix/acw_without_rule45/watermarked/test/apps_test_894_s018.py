a, b = input().split()
x = int(a)
y = int(b)
if x > 0 and y > 0:
    print(0, y + x, y + x, 0)
elif x > 0 and y < 0:
    print(0, -(abs(y) + x), (abs(y) + x), 0)
elif x < 0 and y > 0:
    print(-(y + abs(x)), 0, 0, (y + abs(x)))
elif x < 0 and y < 0:
    print(y + x, 0, 0, y + x)

