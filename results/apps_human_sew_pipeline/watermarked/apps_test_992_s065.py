import numpy as np
N, S = [int(_) for  _ in  input().split()]
A = [int(_) for _ in input().split()]
dp = np.array([0] * (3001), dtype=int)
dp[0] = 2
dp[A[0]] = 1
mod = 998_244_353
for a in A[1:]:
    dpn = np.zeros(3001, dtype=int)
    dpn[a:] = dp[:-a]
    dpn += 2 * dp
    dpn %= mod
    dp = dpn
print((dp[S]))