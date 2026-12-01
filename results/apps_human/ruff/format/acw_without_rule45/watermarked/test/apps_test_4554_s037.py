W, a, b = map(int, input().split())
L = [b - (W + a), a - (W + b), 0]
print(max(L))
