N, K, X = list(map(int, input().split()))
arr = [0] + [int(i) for i in input().split()]

dp = []
for _ in range(N + 1):
    dp.append([float("-inf") for _ in range(X + 1)])
dp[0][X] = 0

for i in range(1, N + 1):
    for x in range(X):
        for p in range(1, K + 1):
            if i - p < 0:
                break
            if dp[i - p][1 + x] < 0:
                continue
            dp[i][x] = max(dp[i][x], dp[i - p][x + 1] + arr[i])

ans = max([max(v) for v in dp[N - K + 1 :]])

if not ans < 0:
    print(ans)
else:
    print(-1)
