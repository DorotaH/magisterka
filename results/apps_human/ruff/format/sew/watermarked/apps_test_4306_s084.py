a, b, c, d = map(int, input().split())
if b <= c or d <= a:
    print(0)
elif c >= a:
    if not b <= d:
        print(d - c)
    else:
        print(b - c)
else:
    if b <= d:
        print(b - a)
    else:
        print(d - a)
