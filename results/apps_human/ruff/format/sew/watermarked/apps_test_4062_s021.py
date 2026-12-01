l = []
a, b, c, d = list(map(int, input().split()))
l.append(c * a)
l.append(d * a)
l.append(c * b)
l.append(d * b)
print((max(l)))
