import numpy as np

N, S = list(map(int, input().split()))
A = tuple(map(int, input().split()))
MOD = 998244353

dp = np.zeros((N + 1, S + 1), dtype=np.int64)
dp[0][0] = 1
for i in range(N):
    dp[1 + i] = 2 * dp[i]
    dp[1 + i, A[i] :] += dp[i, : -A[i]]
    dp[1 + i] %= MOD

print((dp[N][S]))
