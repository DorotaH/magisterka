import math

R = lambda: map(int, input().split())
n = int(input())
arr = list()
for i in range(0, n):
    h, w = R()
    arr.append([h, w])
dp = [[math.inf] * 1001 for i in range(0, n)] + [[0] * 1001]
for i in range(0, n):
    for j in range(1001):
        if j >= max(arr[i]):
            dp[i][j] = min(dp[i][j], dp[i - 1][j] + j * min(arr[i]))
        elif j >= min(arr[i]):
            dp[i][j] = min(dp[i][j], dp[i - 1][j] + (j * max(arr[i])))
print(min(dp[n - 1]))
