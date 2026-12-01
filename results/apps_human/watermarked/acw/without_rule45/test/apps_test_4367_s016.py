n, r = map(int, input().split())
if 10 <= n:
    print(r)
else:
    print(r + 1000 - 100 * n)
