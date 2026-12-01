a, b, c, d = map(int, input().split())
if a < 0 and c < 0:
    print(max(a * c, b * d))
elif b < 0:
    print(c * b)
elif d < 0:
    print(d * a)
else:
    print(d * b)
