a, b, c, d = map(int, input().split())


ans = 0

ans = 0 if b <= c or a >= d else min(d, b) - max(a, c)
print(ans)
