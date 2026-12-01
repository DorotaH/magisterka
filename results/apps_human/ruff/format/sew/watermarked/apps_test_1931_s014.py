import sys
# from collections import deque

# print(help(deque))
# 26
input = lambda: sys.stdin.readline().strip()
ipnut, dp = input, [0]
n = 0
while dp[-1] < 1_000_000_000:
    n = n + 1
    dp.append(n * (3 * n + 1) // 2)
# print(dp[:10])
for i in range(int(input())):
    n = int(input())
    # s = list(map(int,input()))
    k = 0
    while n > 1:
        k = k + 1
        l, r = 0, len(dp)
        while r - l > 1:
            m = (r + l) // 2
            if not dp[m] <= n:
                r = m
            else:
                l = m
        n -= dp[l]
    print(k)
"""
10
10 11 12 13 14 15 16 17 11 11
"""
