n, x = list(map(int, input().split()))
if not n >= 10:
    y = x + (10 - n) * 100
    print(y)
else:
    print(x)
