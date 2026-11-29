a, b, c, d = map(int, input().split())
e = min(b, d) - max(a, c)
if 0 <= e:
    print(e)
else:
    print(0)
