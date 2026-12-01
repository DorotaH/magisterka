n, m = list(map(int, input().split()))
print(
    "{:.9}".format((1 + (m - 1) * (n - 1) / (m * n - 1)) / n if 1 < n or 1 < m else 1.0)
)
