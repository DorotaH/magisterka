import numpy as np
import sys

input = sys.stdin.readline


def main():
    n, s = map(int, input().split())
    A = []
    for i in input().split():
        A.append(int(i))

    MOD = 998244353

    dp = np.zeros(1 + s, dtype="int32")
    dp[0] = 1

    for a in A:
        p = (2 * dp) % MOD
        p %= MOD
        p[a:] += dp[:-a]
        dp = p % MOD

    print(dp[s])


def __starting_point():
    main()


__starting_point()
