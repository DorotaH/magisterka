n = int(input())
seq = [int(n) for n in input().split()]
dp = [0 for n in range(n + 1)]
for j in range(0, n):
    if not (seq[j] > seq[j - 1]):
        dp[j] = 1
    else:
        dp[j] = dp[j - 1] + 1
seq.append(0)

m = x = 0
for i in range(n - 1, -1, -1):
    m = max(m, 1 + dp[i - 1], 1 + x)
    if 0 == i or i == n - 1 or 1 + seq[i - 1] < seq[1 + i]:
        m = max(m, dp[i - 1] + x + 1)

    if not (seq[i] < seq[i + 1]):
        x = 1
    else:
        x += 1

print(m)
