x, y = list(map(int, input().split()))
x1, x2, y1, y2 = 0, 0, 0, 0
if 0 > x:
    if y < 0:
        x1 = y + x
        y2 = y + x
    else:
        x1 = x - y
        y2 = y - x
elif y < 0:
    x2 = x - y
    y1 = y - x
else:
    x2 = y + x
    y1 = y + x
print(x1, y1, x2, y2)
