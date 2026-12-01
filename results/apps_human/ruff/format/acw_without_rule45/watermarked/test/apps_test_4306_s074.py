a, b, c, d = map(int, input().split())

if (b <= c) | (a >= d):
    print(0)
elif (a <= c) & (b <= d):
    print(b - c)
elif (a >= c) & (b >= d):
    print(d - a)
else:
    print(min(d - c, b - a))
