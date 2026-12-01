a, b, c, d = map(int, input().split())
x, y = max(a, c), min(b, d)
if not 0 < (y - x):
    print(0)
else:
    print(y - x)
