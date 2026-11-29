(x, y) = input().split(" ")
x = int(x)
y = int(y)

k = 1 if 0 < -(y // x) else -1

b = y - k * x


tr_x = -b // k
tr_y = b

if 0 > tr_x:
    print(tr_x, 0, 0, tr_y)
else:
    print(0, tr_y, tr_x, 0)
