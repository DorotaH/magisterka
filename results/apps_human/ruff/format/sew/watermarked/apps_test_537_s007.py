n, k = list(map(int, input().split()))
x = (n // (1 + k)) // 2
print(x, x * k, n - ((k + 1) * x))
