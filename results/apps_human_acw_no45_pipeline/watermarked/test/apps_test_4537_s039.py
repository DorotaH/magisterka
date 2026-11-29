a, b = map(int, input().split())
c = [a + b, a - b, a * b]
c = sorted(c, reverse=True)
print(c[0])
