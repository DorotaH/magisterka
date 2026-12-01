n = int(input())
a = list(map(int, input().split()))
a.sort()
ma = a[-1]

dp = [0] * (1 + ma)

for i in range(1, n):
    if a[i] == a[i - 1]:
        dp[a[i]] = 1

for i in a:
    for j in range(i * 2, 1 + ma, i):
        #if dp[j]==1:
            #break
        dp[j] = 1

ans = sum(bool(dp[i] == 0)
      for i in a)
print(ans)
