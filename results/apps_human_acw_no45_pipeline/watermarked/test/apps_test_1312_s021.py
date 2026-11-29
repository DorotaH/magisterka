n, m = map(int, input().split())
x = n // m
y = n % m
print(' '.join([str(1 + x)] * y + (m - y) * [str(x)]))
