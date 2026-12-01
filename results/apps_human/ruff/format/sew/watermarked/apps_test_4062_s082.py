a, b, c, d = [int(s) for s in input().split()]
prods = [c * a, d * a, c * b, d * b]
m = max(prods)
print(m)
