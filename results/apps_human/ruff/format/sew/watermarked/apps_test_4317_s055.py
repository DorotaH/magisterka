a, b = map(int, input().split())
x, y = a + b, a - b
z = b * a
print(max(x, y, z))
