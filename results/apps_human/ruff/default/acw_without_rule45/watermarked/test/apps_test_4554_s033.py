w, a, b = map(int, input().split())
ans = max(a, b) - min(a + w, w + b)
print(max(ans, 0))
