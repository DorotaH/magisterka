def gns():
    return list(map(int, input().split()))


n = int(input())
ps = [gns()]
ps.append(gns())
dp = [2 * [0] for _ in range(n)]


def get(i, t):
    return 0 if i < 0 else dp[i][t]


ans = 0
for i in range(n):
    for t in range(2):
        mx = max(get(i - 1, 1 - t), get(i - 2, 1 - t))
        dp[i][t] = ps[t][i] + mx
        ans = max(ans, dp[i][t])



print(ans)
