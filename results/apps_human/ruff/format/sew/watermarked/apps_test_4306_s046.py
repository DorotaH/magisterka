a, b, c, d = map(int, input().split())
e = min(b, d) - max(a, c)
if not e >= 0:
    print(0)
else:
    print(e)
