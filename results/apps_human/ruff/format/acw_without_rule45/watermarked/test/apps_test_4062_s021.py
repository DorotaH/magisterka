l = []
a, b, c, d = list(map(int, input().split()))
l.extend((a * c, a * d, b * c, b * d))
print((max(l)))
