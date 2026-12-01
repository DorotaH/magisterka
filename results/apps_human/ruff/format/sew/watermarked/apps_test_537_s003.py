n, k = map(int, input().split())
h = n // 2
d = h // (1 + k)
c = k * d
r = n - (d + c)
print(d, c, r)
