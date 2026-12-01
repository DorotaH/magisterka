#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time

(r, c, n, k) = (int(i) for i in input().split())

a = [[int(i) - 1 for i in input().split()] for _ in range(n)]
start = time.time()
ans = 0

for x1 in range(r):
    for y1 in range(c):
        for x0 in range(x1 + 1):
            for y0 in range(1 + y1):
                now = sum(
                    bool(
                        (x0 <= a[i][0])
                        and (x1 >= a[i][0])
                        and (y0 <= a[i][1])
                        and (a[i][1] <= y1)
                    )
                    for i in range(n)
                )
                if now >= k:
                    ans += 1


print(ans)
finish = time.time()
# print(finish - start)
