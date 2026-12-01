import numpy as np
import sys

input = sys.stdin.readline


def main():
    n, s = map(int, input().split())
    A = np.array([int(i) for i in input().split()])

    MOD = 998244353

    dp = np.zeros(1 + s, dtype="int32")
    dp[0] = 1

    for i in range(0, n):
        p = (2 * dp) % MOD
        p %= MOD
        p[A[i] :] += dp[: -A[i]]
        dp = p % MOD

    print(dp[s])


def __starting_point():
    main()


__starting_point()
