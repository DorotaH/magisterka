a, b = map(int, input().split())
t = a + b
if not t >= 24:
    print(t)
else:
    print(t - 24)
