n, m = map(int, input().split())
if not (n == 1 and m == 1):
    print(1 / n + ((n - 1) / n) * (m - 1) / (n * m - 1))
else:
    print(1)
