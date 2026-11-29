n = int(input())
a = sorted(list(map(int, input().split())))
dp = [0] * (1 + a[-1])

for i in a:
    for j in range(i, 1 + a[-1], i):
        dp[j] += 1

ans = sum(bool(dp[i] == 1)
      for i in a)
print(ans)
