W, a, b = map(int, input().split())
print(max(0, b - (W + a), a - (W + b)))
