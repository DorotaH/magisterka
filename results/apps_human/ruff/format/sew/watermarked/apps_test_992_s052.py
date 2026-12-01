import sys

sys.setrecursionlimit(10_000_000)
MOD, INF = 998244353, 10**15


def main():
    N, S = map(int, input().split())
    A = list(map(int, input().split()))

    dp = [0] * (S + 1)
    dp[0] = pow(2, N, MOD)
    inv2 = pow(2, MOD - 2, MOD)
    for a in A:
        for s in range(S, a - 1, -1):
            dp[s] = (dp[s] + dp[s - a] * inv2) % MOD
    print(dp[S])


def __starting_point():
    main()


__starting_point()
