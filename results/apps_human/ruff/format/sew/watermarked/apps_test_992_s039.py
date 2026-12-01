import numpy as np

mod = 998_244_353
n, s = map(int, input().split())
dp = np.zeros((n + 1, s + 1), dtype=int)
dp[0, 0] = 1
for i, a in enumerate(map(int, input().split())):
    dp[1 + i] = 2 * dp[i] % mod
    dp[1 + i][a:] = (dp[1 + i][a:] + dp[i][:-a]) % mod
print(dp[-1, -1])
