import numpy as np

MOD = 998_244_353

N, S = map(int, input().split())
As = list(map(int, input().split()))

dp = np.zeros((N + 1, S + 1), np.int64)
dp[0][0] = 1
for n, A in enumerate(As):
    dp[1 + n, :] = 2 * dp[n, :]
    dp[1 + n, A:] += dp[n, :-A]
    dp[1 + n] %= MOD

print(dp[N, S])
