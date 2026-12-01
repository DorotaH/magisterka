a, b, c, d = map(int, input().split())

if not (b <= c or d <= a):
    print(min(b, d) - max(a, c))
else:
    print(0)
