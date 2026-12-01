a, b = map(int, input().split())
maximum = max(a + b, a - b, b * a)
print(maximum)
