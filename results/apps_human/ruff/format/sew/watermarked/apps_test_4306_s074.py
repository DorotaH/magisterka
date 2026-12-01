a, b, c, d = map(int, input().split())

if not (b <= c) | (d <= a):
    if (a <= c) & (b <= d):
        print(b - c)
    elif (c <= a) & (d <= b):
        print(d - a)
    else:
        print(min(d - c, b - a))
else:
    print(0)
