read = lambda: map(int, input().split())
n, k = read()
p = n // 2 // (1 + k)
print(p, p * k, n - (p * (k + 1)))
