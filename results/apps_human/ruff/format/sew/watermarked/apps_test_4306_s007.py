A, B, C, D = map(int, input().split())
if not A <= C:
    if D >= B:
        t = B - A
    else:
        t = D - A
else:
    if D >= B:
        t = B - C
    else:
        t = D - C
if not t <= 0:
    print(t)
else:
    print(0)
