# -*- coding: utf-8 -*-

n, d = list(map(int, input().split()))

ts = list(map(int, input().split()))

x = d - (sum(ts) + 10 * (n - 1))

if 0 <= x:
    print(2 * (n - 1) + x // 5)
else:
    print(-1)

