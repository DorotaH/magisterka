import sys

t = int(input())
for _ in range(t):
    n, x = list(map(int, input().split()))
    dp = [0 for _ in range(1 + n)]
    s = input()
    cur = 0
    for i in range(n):
        if s[i] == "0":
            cur += 1
        else:
            cur -= 1
        dp[i + 1] = cur
    # print(dp)

    if dp[-1] == 0:
        if min(dp) <= x <= max(dp):
            print(-1)
        else:
            print(0)
        continue
    cnt = 0
    for i in range(n):
        diff = x - dp[i]
        # print(i, diff)
        if dp[-1] * (diff) >= 0 and diff % dp[-1] == 0:
            cnt += 1
    print(cnt)
