n, s = list(map(int, input().split()))
a = list(map(int, input().split()))
mod = 998244353
import numpy as np

dp = np.zeros((n + 1, 3_001), int)
# dp[j]:総和がjになるようにできる空でない部分集合の個数。
dp[0][0] = 1  # 遷移用、実際は0

for i in range(n):
    dp[1 + i] += 2 * dp[i]
    dp[1 + i, a[i] :] += dp[i, : -a[i]]
    dp[1 + i] %= mod
print((dp[n][s]))

# print(dp)
