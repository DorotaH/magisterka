a, b, c, d = map(int, input().split())
ans = max(max(c * a, d * a), max(c * b, d * b))
print(ans)
