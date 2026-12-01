a, b = list(map(int, input().split()))
ans, q = max(a, b), max(a, b)
d = min(a, b)
ans += max(q - 1, d)

print(ans)
