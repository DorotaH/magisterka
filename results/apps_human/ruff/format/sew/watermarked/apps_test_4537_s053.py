a, b = map(int, input().split())
ans = max(a + b, a - b, b * a)
print(ans)
