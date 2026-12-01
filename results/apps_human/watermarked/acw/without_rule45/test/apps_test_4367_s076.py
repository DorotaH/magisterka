#!/usr/bin/env python3
n, r = list(map(int, input().split()))
ans = r
if 10 <= n:
    print(r)
else:
    print((r + 100 * (10 - n)))
