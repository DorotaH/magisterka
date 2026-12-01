n, k = map(int, input().split())

a = n // (2 * (k + 1))

print(a, k * a, n - (a * (k + 1)))
