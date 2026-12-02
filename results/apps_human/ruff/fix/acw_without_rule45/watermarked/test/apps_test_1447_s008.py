n, m = list(map(int, input().split()))
print(f'{(1 + (m - 1) * (n - 1) / (m * n - 1)) / n:.9}' if n > 1 or m > 1 else 1)
