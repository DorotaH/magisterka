n, m = map(int, input().split())
x, y = n // m, n % m
print(" ".join(([str(x + 1)] * y) + ([str(x)] * (m - y))))
