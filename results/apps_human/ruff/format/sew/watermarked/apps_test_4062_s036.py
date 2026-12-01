a, b, c, d = map(int, input().split())
e, f = a * c, a * d
g, h = b * c, b * d

print(max(e, f, g, h))
