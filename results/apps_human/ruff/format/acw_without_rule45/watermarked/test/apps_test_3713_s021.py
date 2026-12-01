n = int(input())
s = input()

dp = n * [1]

for i in range(1, n):
    dp[i] = max(dp[i], dp[i - 1] + 1) if s[i] != s[i - 1] else dp[i - 1]
print(min(n, 2 + max(dp)))
