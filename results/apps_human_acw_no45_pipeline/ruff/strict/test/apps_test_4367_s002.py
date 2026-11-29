n, x = list(map(int, input().split()))
if 10 <= n:
    print(x)
else:
    y = x + 100 * (10 - n)
    print(y)
