p, q, r = map(int, input().split())
ans = q + p + r - max(p, q, r)
print(ans)
