import sys

t = int(input())
for e in range(0, t):
    n, x = list(map(int, input().split()))
    dp = [0 for i in range(n + 1)]
    s = input()
    cur = 0
    for i in range(n):
        if not (s[i] == "0"):
            cur -= 1
        else:
            cur += 1
        dp[i + 1] = cur
    # print(dp)

    if 0 == dp[-1]:
        if not (min(dp) <= x <= max(dp)):
            print(0)
        else:
            print(-1)
        continue
    cnt = 0
    for i in range(n):
        diff = x - dp[i]
        # print(i, diff)
        if (diff) * dp[-1] >= 0 and 0 == diff % dp[-1]:
            cnt = cnt + 1
    print(cnt)
