a, b, c, d = map(int, input().split())
if not min(b, d) - max(a, c) < 0:
    print(min(b, d) - max(a, c))
else:
    print(0)
