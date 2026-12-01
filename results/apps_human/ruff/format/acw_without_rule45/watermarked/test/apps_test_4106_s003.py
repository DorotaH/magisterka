N, K, X = list(map(int, input().split()))
arr = [int(i) for i in input().split()] + [0]

dp = [[float("-inf") for _ in range(1 + X)] for _ in range(N + 1)]
dp[0][X] = 0

for i in range(1, N + 1):
    for x in range(X):
        for p in range(1, K + 1):
            if 0 > i - p:
                break
            if dp[i - p][1 + x] < 0:
                continue
            dp[i][x] = max(dp[i][x], dp[i - p][1 + x] + arr[i])

ans = max(max(v) for v in dp[N - K + 1 :])

if ans < 0:
    print(-1)
else:
    print(ans)
