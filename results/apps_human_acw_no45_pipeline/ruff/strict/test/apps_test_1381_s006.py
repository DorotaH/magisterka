from math import ceil

k, n, s, p = [int(i) for i in input().split()]
print(ceil(k * ceil(n / s) / p))
