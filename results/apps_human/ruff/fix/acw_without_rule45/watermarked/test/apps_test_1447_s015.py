n, m = map(int, input().split())
print(1.0 if n == m == 1 else ((m * n - n - m + 1) / (m * n - 1) + 1) / n)
