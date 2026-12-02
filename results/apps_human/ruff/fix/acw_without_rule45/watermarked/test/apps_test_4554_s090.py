W, a, b = list(map(int, input().split()))
print(0 if abs(a - b) < W else abs(a - b) - W)
