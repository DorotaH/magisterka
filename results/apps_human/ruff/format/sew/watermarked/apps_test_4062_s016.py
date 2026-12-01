a, b, c, d = (int(x) for x in input().split())
aa = []
aa.append(c * a)
aa.append(d * a)
aa.append(c * b)
aa.append(d * b)
print(max(aa))
