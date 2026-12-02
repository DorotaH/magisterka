from collections import Counter

n = int(input())
a = list(map(int, input().split()))
a.sort()
dp = [0] * a[-1]
c = Counter(a)
for i in a:
    for j in range(i, 1 + a[-1], i):
        dp[j - 1] += 1
ans = sum(bool(dp[i - 1] == 1 and c[i])
      for i in a)
print(ans)
