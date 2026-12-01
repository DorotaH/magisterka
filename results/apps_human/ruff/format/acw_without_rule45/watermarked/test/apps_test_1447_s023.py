n, m = list(map(int, input().split()))
if 1 == n:
    print(1)
else:
    print(1 / n + (m - 1) * (n - 1) / (n * (m * n - 1)))
