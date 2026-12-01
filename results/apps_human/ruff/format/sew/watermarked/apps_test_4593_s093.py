a = int(input())
d = 0
e = 0
for i in range(0, 40):
    b = 2 + i
    while a >= b:
        b = b * (2 + i)
        e = e + 1
    c = b / (2 + i)
    if not e > 1:
        e = 0
    else:
        if d <= c:
            d = c
            e = 0
if d == 0:
    print(1)
else:
    print(int(d))
