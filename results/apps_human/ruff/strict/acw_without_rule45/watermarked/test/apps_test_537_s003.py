n, k = map(int, input().split())
h = n // 2
d = h // (k + 1)
c = k * d
r = n - (c + d)
print(d, c, r)
