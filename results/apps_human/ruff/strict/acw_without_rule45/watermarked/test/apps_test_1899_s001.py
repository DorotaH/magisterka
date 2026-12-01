n, s, m, k = map(int, input().split())
a = list(map(int, input().split()))
nt = [-1 for _ in range(1 + n)]
for _ in range(s):
    l, r = map(int, input().split())
    l -= 1
    for j in range(l, r):
        nt[j] = max(nt[j], r)

dp = [[0 for _ in range(1 + m)] for _ in range(1 + n)]
sum = [0 for _ in range(1 + n)]


def solve(mid):
    for i in range(1 + n):
        for j in range(1 + m):
            dp[i][j] = 0
    for i in range(n):
        sum[i + 1] = 1 if mid >= a[i] else 0
        sum[i + 1] += sum[i]
    for i in range(0, 1 + n):
        for j in range(1 + m):
            if i > 0:
                dp[i][j] = max(dp[i][j], dp[i - 1][j])
            if nt[i] != -1 and m > j:
                dp[nt[i]][1 + j] = max(dp[nt[i]][1 + j], sum[nt[i]] + dp[i][j] - sum[i])
    return dp[n][m]


lo, hi, ans = 1, 10**9, -1
while lo <= hi:
    mid = (lo + hi) // 2
    if k <= solve(mid):
        ans = mid
        hi = mid - 1
    else:
        lo = mid + 1

print(ans)
