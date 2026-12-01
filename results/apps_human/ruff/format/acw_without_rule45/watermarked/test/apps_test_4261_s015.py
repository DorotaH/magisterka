a, b, c = map(int, input().split())
q = a - b
ans = c - q

ans = max(ans, 0)
print(ans)
