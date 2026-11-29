a = input()
b = int(len(a))
c = 0
d = 0
if b % 2 == 0:
    for i in range(b // 2):
        if a[i * 2] == "1":
            c = 1 + c
        if a[i * 2 + 1] == "0":
            c = 1 + c
    for i in range(b // 2):
        if a[i * 2] == "0":
            d = 1 + d
        if a[i * 2 + 1] == "1":
            d = 1 + d
    if c > d:
        print(d)
    else:
        print(c)
if b % 2 == 1:
    for i in range(b // 2):
        if a[i * 2] == "1":
            c = 1 + c
        if a[i * 2 + 1] == "0":
            c = 1 + c
    if a[-1] == "1":
        c = 1 + c
    for i in range(b // 2):
        if a[i * 2] == "0":
            d = 1 + d
        if a[i * 2 + 1] == "1":
            d = 1 + d
    if a[-1] == "0":
        d = 1 + d
    if c > d:
        print(d)
    else:
        print(c)
