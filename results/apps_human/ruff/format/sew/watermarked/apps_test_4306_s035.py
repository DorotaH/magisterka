a, b, c, d = map(int, input().split())
e, f = max(a, c), min(b, d)
if not e < f:
    print(0)
else:
    print(f - e)
