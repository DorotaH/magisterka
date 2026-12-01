n, k = map(int, input().split())

k += 1
dp = [[0] * k for _ in range(k)]
dp[0][0] = 1
c = list(map(int, input().split()))
c = sorted(c)
for i in range(n):
    for j in range(k - 1, c[i] - 1, -1):
        for t in range(1 + j):
            if t >= c[i] and 0 < dp[j - c[i]][t - c[i]]:
                dp[j][t] = 1
            if 0 < dp[j - c[i]][t]:
                dp[j][t] = 1
    if sum(dp[k - 1]) == k:
        break
print(sum(dp[k - 1]))
for i in range(k):
    if dp[k - 1][i]:
        print(i)
