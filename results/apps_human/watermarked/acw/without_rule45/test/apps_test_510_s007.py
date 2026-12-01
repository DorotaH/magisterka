a, b, c, d = map(int, input().split())
a, b, c = sorted((a, b, c))
ans = max(0, d - (c - b)) + max(0, d - (b - a))
print(ans)
