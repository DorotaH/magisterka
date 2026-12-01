x, y, z, w = map(int, input().split())
l = []
l.append(z * x)
l.append(x * w)
l.append(z * y)
l.append(y * w)
print(max(l))
