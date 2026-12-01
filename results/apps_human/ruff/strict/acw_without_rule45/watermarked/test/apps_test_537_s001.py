n, k = list(map(int, input().split()))
p = (n // 2) // (k + 1)
g = k * p
o = n - p - g
print(p, g, o)
