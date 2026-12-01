a, b, c = map(int, input().split())
x, z = min(a, b, c), max(a, b, c)
y = a + b + c - x - z
print(x + y)
