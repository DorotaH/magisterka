n = int(input())
a = list(map(int, input().split()))

INF = 10**9

dp = [[-INF] * 3 for i in range(n)]
for i in range(0, n):
    dp[i][0] = dp[i][2] = 1
    if i > 0:
        dp[i][1] = 2


def upd(i, cr, nx):
    dp[1 + i][nx] = max(dp[1 + i][nx], 1 + dp[i][cr])


for i in range(0, n - 1):
    for j in range(0, 3):
        cur = dp[i][j]

        if 0 == j:
            if not a[i + 1] > a[i]:
                upd(i, j, 2)
            else:
                upd(i, j, 0)
                upd(i, j, 2)
        elif 1 == j:
            if a[i + 1] > a[i]:
                upd(i, j, 1)
        else:
            if i > 0 and a[1 + i] > 1 + a[i - 1]:
                upd(i, j, 1)


ans = 0
for i in range(0, n):
    ans = max(ans, max(dp[i]))

print(ans)
