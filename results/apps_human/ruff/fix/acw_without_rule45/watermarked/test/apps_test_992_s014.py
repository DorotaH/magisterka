mod1, mod2 = 7 + 10**9, 998244353
mod = mod2
n, s = map(int, input().split())
dp = [0] * (1 + s)
dp[0] = 1
for a in map(int, input().split()):
    dp = [(dp[i] * 2 + (0 if i < a else dp[i - a])) % mod for i in range(1 + s)]
print(dp[-1])
