a = input()
b, c = int(len(a)), 0
d = 0
if 0 == b % 2:
    for i in range(0, b // 2):
        if a[2 * i] == "1":
            c += 1
        if a[1 + 2 * i] == "0":
            c += 1
    for i in range(0, b // 2):
        if a[2 * i] == "0":
            d += 1
        if a[1 + 2 * i] == "1":
            d += 1
    if not c > d:
        print(c)
    else:
        print(d)
if 1 == b % 2:
    for i in range(0, b // 2):
        if a[2 * i] == "1":
            c += 1
        if a[1 + 2 * i] == "0":
            c += 1
    if a[-1] == "1":
        c += 1
    for i in range(0, b // 2):
        if a[2 * i] == "0":
            d += 1
        if a[1 + 2 * i] == "1":
            d += 1
    if a[-1] == "0":
        d += 1
    if not c > d:
        print(c)
    else:
        print(d)
