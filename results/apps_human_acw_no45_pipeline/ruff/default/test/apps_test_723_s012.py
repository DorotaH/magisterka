import math

R = lambda: map(int, input().split())
n = int(input())
arr = []
for _ in range(n):
    h, w = R()
    arr.append([h, w])
dp = [1001 * [math.inf] for _ in range(n)] + [1001 * [0]]
for i in range(n):
    for j in range(1001):
        if max(arr[i]) <= j:
            dp[i][j] = min(dp[i][j], dp[i - 1][j] + min(arr[i]) * j)
        elif min(arr[i]) <= j:
            dp[i][j] = min(dp[i][j], dp[i - 1][j] + max(arr[i]) * j)
print(min(dp[n - 1]))
