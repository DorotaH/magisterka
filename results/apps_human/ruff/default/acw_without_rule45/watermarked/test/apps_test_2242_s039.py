S = input()
ans, n = 0, len(S)
dp = (2019) * [0]
s, dp[0], k = 0, 1, 1
for i in range(1, 1 + n):
    s = (s + k * int(S[-i])) % 2019
    k = (k * 10) % 2019
    ans += dp[s]
    dp[s] += 1
print(ans)
