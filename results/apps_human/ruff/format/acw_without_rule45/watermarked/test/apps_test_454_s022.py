def f(n, k):
    md = 7 + 10**9
    if k % 2:
        print((0))
        return
    k //= 2
    dp = [[[0] * (n**2) for _ in range(2 + n)] for __ in range(1 + n)]
    dp[0][0][0] = 1
    for i in range(1, 1 + n):
        dpi1 = dp[i - 1]
        for j in range(i + 1):
            for s in range(j, k + 1):
                # 片側、水平、両方上
                #            print(i,j,s)
                tmp = (
                    j * dpi1[j][s - j] * 2
                    + dpi1[j][s - j]
                    + dpi1[1 + j][s - j] * (1 + j) ** 2
                )
                if j:
                    # 両方保留
                    tmp += dp[i - 1][j - 1][s - j]
                dp[i][j][s] = tmp % md
    print((dp[n][0][k]))


n, k = list(map(int, input().split()))
f(n, k)
