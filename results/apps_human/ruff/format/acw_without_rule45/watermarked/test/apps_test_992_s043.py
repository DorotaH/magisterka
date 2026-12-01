def main():
    mod = 998244353
    n, s = list(map(int, input().split()))
    a = list(map(int, input().split()))
    a = [i for i in a if i <= s]
    dp = [0 for i in range(1 + s)]
    half = pow(2, mod - 2, mod)
    for i in a:
        dp2 = list(dp)
        dp2[i] = (pow(2, n - 1, mod) + dp2[i]) % mod
        for j in range(s - i + 1):
            dp2[i + j] = (dp2[i + j] + half * dp[j]) % mod
        dp = dp2
    print((dp[s]))


main()
