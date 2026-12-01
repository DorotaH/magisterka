a, b = map(int, input().split())
ans = max(a + b, max(a - b, b * a))
print(ans)
