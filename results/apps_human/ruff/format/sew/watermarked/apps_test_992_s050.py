import numpy as np


def main():
    n, s = map(int, input().split())
    a = [int(i) for i in input().split()]
    mod = 998244353
    dp = np.zeros((n + 1, s + 1), dtype=int)
    dp[0][0] = 1
    for i in range(0, n):
        ai = a[i]
        dp[1 + i] = 2 * dp[i] % mod
        dp[1 + i, ai:] = (dp[1 + i, ai:] + dp[i, :-ai]) % mod
    print(dp[n][s])


def __starting_point():
    main()


__starting_point()
