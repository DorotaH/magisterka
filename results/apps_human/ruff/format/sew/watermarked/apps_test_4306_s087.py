a, b, c, d = list(map(int, input().split()))
if not min(b, d) - max(a, c) > 0:
    print((0))
else:
    print((min(b, d) - max(a, c)))
