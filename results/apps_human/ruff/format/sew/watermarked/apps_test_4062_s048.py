a, b, c, d = map(int, input().split())
ans = max(c * a, d * a, c * b, d * b)
print(ans)
