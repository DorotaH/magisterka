def main():
    mod = 998_244_353
    n, s = list(map(int, input().split()))
    a = list(map(int, input().split()))
    a = [i for i in a if i <= s]
    dp, half = [0 for i in range(s + 1)], pow(2, mod - 2, mod)
    for i in a:
        dp2 = [j for j in dp]
        dp2[i] = (dp2[i] + pow(2, n - 1, mod)) % mod
        for j in range(0, s - i + 1):
            dp2[j + i] = (dp2[j + i] + dp[j] * half) % mod
        dp = dp2
    print((dp[s]))


main()
