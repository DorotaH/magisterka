a, b, c = list(map(int, input().split()))
mi, ma = min(a, b, c), max(a, b, c)
sr = a + b + c - mi - ma
print((ma - sr) + (sr - mi))
