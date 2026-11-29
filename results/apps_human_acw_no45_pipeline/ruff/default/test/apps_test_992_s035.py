import numpy as np

mod = 998244353
n, s = map(int, input().split())
dp = np.zeros(1 + s, dtype=int)
dp[0] = 1
for a in map(int, input().split()):
    pre_dp = dp
    dp = 2 * pre_dp % mod
    dp[a:] = (pre_dp[:-a] + dp[a:]) % mod
print(dp[-1])
