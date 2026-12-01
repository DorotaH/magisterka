a, b, c, d = map(int, input().split())
x, y = a * c, a * d
z, w = b * c, b * d
n = max(x, y, z, w)
print(n)
