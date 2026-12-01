a, b, t = map(int, input().split())
ans = nt = 0
while nt + a <= t:
    nt += a
    ans += b
print(ans)
