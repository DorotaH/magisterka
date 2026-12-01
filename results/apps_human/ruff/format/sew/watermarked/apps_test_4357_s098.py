a, b, c = map(int, input().split())
X, Y = 10 * a + b + c, a + 10 * b + c
Z = a + b + (10 * c)
print(max(X, max(Y, Z)))
