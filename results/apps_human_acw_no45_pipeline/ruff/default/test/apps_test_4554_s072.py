W, a, b = map(int, input().split())
ans = 0 if W > abs(a - b) else abs(a - b) - W
print(ans)
