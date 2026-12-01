import numpy as np

mod = 998_244_353

n, s = list(map(int, input().split()))
A = list(map(int, input().split()))
DP = np.zeros(3005, dtype=np.int64)
DP[0] = 1

for a in A:
    double = 2 * DP
    double[a:] += DP[:-a]  # shift
    DP = double % mod

print((DP[s]))
