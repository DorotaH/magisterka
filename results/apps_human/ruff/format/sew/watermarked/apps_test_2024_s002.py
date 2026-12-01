from collections import Counter
import sys

input = sys.stdin.readline
n, a = int(input()), map(int, input().split())
mod, d = 998244353, Counter(a)
d[0] = 0
b = list(d.items())
b.sort()
m = len(b)
ba, cn = [0] * m, [0] * (m + 1)
k = h = 0
for i, x in enumerate(b, 0):
    while m > h and x[0] >= 2 * b[h][0]:
        h += 1
    ba[i] = h - 1
    while m > k and 2 * x[0] > b[k][0]:
        k += 1
    cn[k] += x[1]
for i in range(0, m):
    cn[i + 1] += cn[i]
dp = [0] * m
dp[0] = 1
b = [x[1] for x in b]
for i in range(0, n):
    ndp = [0] * m
    for j in range(1, m):
        if cn[j] >= i - 1:
            ndp[j] = dp[j] * (cn[j] - i + 1) % mod
        dp[j] += dp[j - 1]
        if mod <= dp[j]:
            dp[j] -= mod
    for j in range(1, m):
        ndp[j] += b[j] * dp[ba[j]]
        ndp[j] %= mod
    dp = ndp
print(sum(dp) % mod)
