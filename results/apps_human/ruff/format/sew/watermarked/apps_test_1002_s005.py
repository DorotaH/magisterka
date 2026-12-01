# -*- coding: utf-8 -*-

n, d = list(map(int, input().split()))

ts = list(map(int, input().split()))

x = d - (sum(ts, 0) + ((n - 1) * 10))

if not x >= 0:
    print(-1)
else:
    print(2 * (n - 1) + x // 5)
