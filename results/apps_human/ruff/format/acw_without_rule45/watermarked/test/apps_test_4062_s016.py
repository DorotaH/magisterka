a, b, c, d = (int(x) for x in input().split())
aa = [a * c, a * d, b * c, b * d]
print(max(aa))
