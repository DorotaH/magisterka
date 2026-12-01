n, m = map(int, input().split())
if m * n == 1:
    print(1)
else:
    print(1 / n + (m - 1) * (n - 1) / (n * (m * n - 1)))
