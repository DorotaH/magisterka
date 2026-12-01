a, b, c, d = (int(x) for x in input().split())
list = [c * a, d * a, c * b, d * b]
print(max(list))
