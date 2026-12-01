import sys

sys.setrecursionlimit(10_000_000)
MOD = 998244353
INF = 10**15
import numpy as np


def main():
    N, S = map(int, input().split())
    A = list(map(int, input().split()))

    dp = np.zeros(1 + S, np.int64)
    dp[0] = pow(2, N, MOD)
    inv2 = pow(2, MOD - 2, MOD)
    for a in A:
        dp[a:] = np.mod(dp[a:] + (dp[:-a] * inv2), MOD)
    print(dp[S])


def __starting_point():
    main()


__starting_point()
