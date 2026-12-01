n, k = list(map(int, input().split()))

mw = n // 2

d = mw // (1 + k)

print(d, k * d, n - (d * (1 + k)))
