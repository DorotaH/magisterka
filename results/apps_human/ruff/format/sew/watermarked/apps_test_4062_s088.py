a, b, c, d = [int(s) for s in input().split()]
prods = [c * a, d * a, c * b, d * b]
print(max(prods))
