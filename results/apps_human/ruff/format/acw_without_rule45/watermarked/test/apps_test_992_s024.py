n, s = map(int, input().split())
a = [int(j) for j in input().split()]
dp = [0] * (3000 + 1)
dp[0] = 1
import numpy as np

pre = np.array(dp)
mod = 998244353
for i in a:
    dp = 2 * pre
    dp[i:] += pre[:-i]
    dp %= mod
    pre = dp
print(dp[s])
