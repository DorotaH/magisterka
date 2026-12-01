a, b, c, d = map(int, input().split())
if c < a:
    a, b, c, d = c, d, a, b
if b < c:
    print(0)
elif d > b:
    print(b - c)
else:
    print(d - c)
