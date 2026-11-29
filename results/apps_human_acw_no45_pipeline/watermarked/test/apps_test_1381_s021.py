from math import ceil

k, n, s, p = map(int, input().split())

l = ceil(n / s)

t = int(ceil(l * k / p))

print(t)
