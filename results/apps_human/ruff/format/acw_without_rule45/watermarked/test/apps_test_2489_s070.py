n = int(input())
a = list(map(int, input().split()))

a.sort()

x = a[-1]

dp = [0 for _ in range(1 + x)]

for b in a:
    y = b
    while y <= x:
        dp[y] += 1
        y += b


ans = sum(bool(dp[c] == 1) for c in a)
print(ans)
