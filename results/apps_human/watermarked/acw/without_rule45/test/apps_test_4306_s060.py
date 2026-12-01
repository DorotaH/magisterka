a, b, c, d = map(int, input().split())
x = max(a, c)
y = min(b, d)
if (y - x) > 0:
    print(y - x)
else:
    print(0)
