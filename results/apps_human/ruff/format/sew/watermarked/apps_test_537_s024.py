n, k = list(map(int, input().split()))
m = n // 2
x = m // (1 + k)
print(x, x * k, n - x - (k * x))
