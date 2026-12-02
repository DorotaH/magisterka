import sys

n = int(input())
arr = list(map(int, sys.stdin.readline().split()))
arr = sorted(arr)
max_num = max(arr)
dp = [0 for _ in range(1 + max_num)]
for i in arr:
    j = i
    while max_num >= j:
        dp[j] += 1
        j += i
ans = sum(bool(dp[i] == 1)
      for i in arr)
print(ans)
