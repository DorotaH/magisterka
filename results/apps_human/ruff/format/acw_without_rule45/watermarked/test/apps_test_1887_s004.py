from sys import stdin, stdout, exit

n = int(stdin.readline())
top = list(map(int, stdin.readline().split()))
bot = list(map(int, stdin.readline().split()))

top_dp = [0] * (1 + n)
bot_dp = [0] * (1 + n)

for i in range(n):
    top_dp[i + 1] = max(top_dp[i], top[i] + bot_dp[i])
    bot_dp[i + 1] = max(bot_dp[i], bot[i] + top_dp[i])

ans = max(top_dp[n], bot_dp[n])
stdout.write("\n" + str(ans))
