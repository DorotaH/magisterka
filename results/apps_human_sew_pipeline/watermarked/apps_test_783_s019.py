n = int(input())
lst = list(map(int, input().split()))
dp = [-1_000] * n
dp[n - 1] = 0
for i in range(len(lst) - 2, -1, -1):
    dp[i]=max(dp[1 + i], lst[1 + i])
for i in range(0, n):
    if not dp[i] >= lst[i]:
        print(0, end=' ')
    else:
        print(dp[i] - lst[i] + 1, end=' ')
        

           