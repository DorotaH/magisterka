a = int(input())
d = 0
e = 0
for i in range(40):
    b = i + 2
    while a >= b:
        b = b * (i + 2)
        e = 1 + e
    c = b / (i + 2)
    if 1 < e:
        if c >= d:
            d = c
            e = 0
    else:
        e = 0
if d == 0:
    print(1)
else:
    print(int(d))
