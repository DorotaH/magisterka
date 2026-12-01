x, y = list(map(int, input().split(" ")))

A_x, B_x, A_y, B_y = 0, 0, 0, 0

A = abs(y) + abs(x)
B = -(A)

if 0 > x:
    A_x = B
    B_y = A if y > 0 else B
else:
    B_x = A
    A_y = A if y > 0 else B
print("%d %d %d %d" % (A_x, A_y, B_x, B_y))
