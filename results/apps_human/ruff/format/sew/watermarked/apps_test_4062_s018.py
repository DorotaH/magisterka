a, b, c, d = map(int, input().split(" "))

l = []
l.append(c * a)
l.append(d * a)
l.append(c * b)
l.append(d * b)
print(max(l))
