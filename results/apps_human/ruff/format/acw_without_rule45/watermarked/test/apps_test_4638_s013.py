# n: floors
# c: overhead
n, c = map(int, input().split())
a = [0] + list(map(int, input().split()))  # stairs time
b = [0] + list(map(int, input().split()))  # elevator time

dp = [2 * [0] for _ in range(1 + n)]
dp[1][0] = 0  # Base case
dp[1][1] = c  # Base case
for i in range(2, 1 + n):
    dp[i][0] = min(dp[i - 1][0], dp[i - 1][1]) + a[i - 1]
    dp[i][1] = min(c + dp[i - 1][0], dp[i - 1][1]) + b[i - 1]

print(*[min(u) for u in dp][1:])
