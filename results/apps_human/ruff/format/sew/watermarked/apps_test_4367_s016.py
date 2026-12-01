n, r = map(int, input().split())
if not n >= 10:
    print(r + 1000 - 100 * n)
else:
    print(r)
