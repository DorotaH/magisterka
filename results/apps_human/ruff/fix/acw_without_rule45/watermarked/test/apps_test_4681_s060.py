n = int(input())
dp = [0] * (3 + n)

dp[0] = 2
dp[1] = 1
if n <= 1:
    print(dp[n])
    return

for i in range(2, 1 + n):
    dp[i] = dp[i - 1] + dp[i - 2]

print(dp[n])
