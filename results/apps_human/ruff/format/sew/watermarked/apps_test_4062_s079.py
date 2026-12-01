a, b, c, d = list(map(int, input().split()))
print((max(max(c * a, d * a), max(c * b, d * b))))
