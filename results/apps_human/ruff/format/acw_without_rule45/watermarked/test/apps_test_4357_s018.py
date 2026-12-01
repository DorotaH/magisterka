a, b, c = map(int, input().split())
print(max(a * 10 + b + c, a + 10 * b + c, a + b + 10 * c))
