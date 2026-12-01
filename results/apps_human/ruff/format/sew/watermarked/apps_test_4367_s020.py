N, R = map(int, input().split())
ans = 0
if not N >= 10:
    ans += R + 100 * (10 - N)
else:
    ans += R
print(ans)
