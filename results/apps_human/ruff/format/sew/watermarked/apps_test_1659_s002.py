d = 0
a, b = list(map(int, input().split(" ")))
ic = b
for i in range(a):
    x, y = list(map(str, input().split(" ")))
    if not (x == "+"):
        if int(y) > ic:
            d += 1
        else:
            ic -= int(y)
    else:
        ic += int(y)
print(ic, d)
