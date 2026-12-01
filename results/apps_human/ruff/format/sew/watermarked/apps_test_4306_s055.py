a, b, c, d = map(int, input().split())
e = f = 0
if a < c:
    e = c
else:
    e = a
if b < d:
    f = b
else:
    f = d
if not e <= f:
    print(0)
else:
    print(f - e)
