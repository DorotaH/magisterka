a, b, c, d = list(map(int, input().split()))
s, t = a * c, a * d
u, v = b * c, b * d
print((max(s, t, u, v)))
