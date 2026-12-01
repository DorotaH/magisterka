n, m = list(map(int, input().split()))
s = list(map(int, input().split())) + [0]
dp = [[[False for _ in range(1 + m)] for _ in range(1 + m)] for _ in range(2)]
dp[0][0][0] = True
cur = 0
for i in range(1, 1 + n):
    cur += 1
    cur %= 2
    last = (cur + 1) % 2
    for j in range(1 + m):
        for k in range(1 + j):
            if j - s[i] > -1 and -1 < k - s[i]:
                dp[cur][j][k] = (
                    dp[last][j][k]
                    or dp[last][j - s[i]][k]
                    or dp[last][j - s[i]][k - s[i]]
                )
            elif j - s[i] > -1:
                dp[cur][j][k] = dp[last][j][k] or dp[last][j - s[i]][k]
            elif -1 < k - s[i]:
                dp[cur][j][k] = dp[last][j][k] or dp[last][j - s[i]][k - s[i]]
            else:
                dp[cur][j][k] = dp[last][j][k]

ans = [i for i in range(k + 1) if dp[cur][k][i]]
print(len(ans))
print(*ans)
