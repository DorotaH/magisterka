n, a = int(input()), list(map(int, input().split()))
a.sort()

dp = [0] * a[-1]
for x in a:
    if 0 == dp[x - 1]:
        y = x * 2
        while a[-1] >= y:
            dp[y - 1] = 1
            y += x

sum, d = 0, [0] * a[-1]
for i in a:
    if 0 == dp[i - 1]:
        d[i - 1] += 1
for i in a:
    if 1 == d[i - 1]:
        sum += 1
print(sum)
