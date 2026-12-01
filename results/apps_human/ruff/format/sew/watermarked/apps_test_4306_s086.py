a, b, c, d = list(map(int, input().split()))
if not (a >= d or c >= b):
    print((min(b, d) - max(a, c)))
else:
    print((0))
