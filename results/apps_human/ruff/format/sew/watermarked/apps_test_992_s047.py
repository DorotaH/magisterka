import numpy as np

MOD = 998_244_353


def main():
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    dp = np.zeros((n + 1, s + 1), dtype=np.int64)
    dp[0][0] = 1
    for i in range(0, n):
        dp[i][MOD <= dp[i]] %= MOD
        dp[1 + i] += 2 * dp[i]
        if a[i] <= s:
            dp[i + 1][a[i] :] += dp[i][: -a[i]]
    print(dp[n][s] % MOD)


def __starting_point():
    main()


__starting_point()
