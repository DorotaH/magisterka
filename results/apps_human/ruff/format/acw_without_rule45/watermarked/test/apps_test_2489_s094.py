n = int(input())
a = sorted(list(map(int, input().split())))
dp = [0] * (m := 1 + a[-1])
for i in a:
    dp[i] += 1
for i in a:
    for j in range(i * 2, m, i):
        dp[j] += 1
ans = sum(bool(dp[i] == 1) for i in a)
print(ans)
