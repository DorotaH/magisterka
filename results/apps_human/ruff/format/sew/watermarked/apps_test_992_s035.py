import numpy as np

mod = 998_244_353
n, s = map(int, input().split())
dp = np.zeros(s + 1, dtype=int)
dp[0] = 1
for a in map(int, input().split()):
    pre_dp = dp
    dp = 2 * pre_dp % mod
    dp[a:] = (dp[a:] + pre_dp[:-a]) % mod
print(dp[-1])
