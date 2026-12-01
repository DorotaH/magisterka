n, r = map(int, input().split())
if not n >= 10:
    k = n
    x = r + 100 * (10 - k)
    print(x)
else:
    print(r)
