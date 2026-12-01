(x, y) = input().split(" ")
x = int(x)
y = int(y)

if -(y // x) > 0:
    k = 1
else:
    k = -1

b = y - (k * x)


tr_x, tr_y = -b // k, b

if not tr_x < 0:
    print(0, tr_y, tr_x, 0)
else:
    print(tr_x, 0, 0, tr_y)
