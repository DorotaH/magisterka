W, a, b = map(int, input().split())
ans = 0 if abs(a - b) < W else abs(a - b) - W
print(ans)
