n, d = [int(i) for i in input().split()]
a = input()
dp = [1e9] * n
dp[0] = 0
for i in range(1, n):
    if a[i] == "0":
        continue
    for j in range(1, 1 + d):
        if i - j < 0:
            break
        dp[i] = min(dp[i], 1 + dp[i - j])
print(dp[-1] if dp[-1] != 1e9 else -1)
