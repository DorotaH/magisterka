a, b, c, d = map(int, input().split())
if a >= 0 and 0 <= b:
    if 0 <= d:
        print(b * d)
    else:
        print(a * d)
elif a < 0 and 0 <= b:
    if 0 <= c and 0 <= d:
        print(b * d)
    elif 0 > c and 0 <= d:
        if abs(c) * abs(a) >= b * d:
            print(abs(c) * abs(a))
        else:
            print(b * d)
    elif 0 > c:
        print(a * c)
elif a < 0:
    if 0 <= c and 0 <= d:
        print(b * c)
    elif 0 > c:
        print(a * c)
