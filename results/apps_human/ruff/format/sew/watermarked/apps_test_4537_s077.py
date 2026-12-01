a, b = list(map(int, input().split()))
x = max(b * a, max(a + b, a - b))
print(x)
