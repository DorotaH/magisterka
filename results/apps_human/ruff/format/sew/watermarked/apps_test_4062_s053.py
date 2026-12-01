a, b, c, d = map(int, input().split())
ans = max(c * a, d * b, d * a, c * b)
print(ans)
