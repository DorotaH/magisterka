a, b, t = map(int, input().split())
ans = 0
nt  = 0
while (a + nt <= t):
    nt += a
    ans += b
print(ans)
