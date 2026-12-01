n, m = map(int, input().split())

if not (n == 1 or m == 1):
    print((n - 1) * (m - 1))
else:
    print(0)
