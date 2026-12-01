a, b, c, d = map(int, input().split())

print(max(max(c * a, d * b), max(d * a, c * b)))
