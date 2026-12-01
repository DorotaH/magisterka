n, k = list(map(int, input().split()))
p = (n // 2) // (1 + k)
g = p * k
o = n - p - g
print(p, g, o)
