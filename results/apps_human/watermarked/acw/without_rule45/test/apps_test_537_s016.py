read = lambda: map(int, input().split())
n, k = read()
p = n // 2 // (k + 1)
print(p, k * p, n - p * (k + 1))
