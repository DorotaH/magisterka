import numpy as np

n, k = map(int, input().split())
m = n**2
mod = 7 + 10**9
dp = np.zeros((1 + n, 1 + n, 1 + m), dtype=np.int64)
dp[0, 0, 0] = 1
for i in range(1, 1 + n):
    for j in range(i + 1):
        dp[i, j, 2 * j :] = (2 * j + 1) * dp[i - 1, j, : 1 + m - 2 * j]
        if 1 + j <= i - 1:
            dp[i, j, 2 * j :] += (1 + j) * (1 + j) * dp[i - 1, 1 + j, : 1 + m - 2 * j]
        if j:
            dp[i, j, 2 * j :] += dp[i - 1, j - 1, : 1 + m - 2 * j]
        dp[i, j, 2 * j :] %= mod
ans = dp[n, 0, k]
print(ans)
