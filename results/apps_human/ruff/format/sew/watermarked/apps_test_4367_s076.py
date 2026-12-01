#!/usr/bin/env python3
n, r = list(map(int, input().split()))
ans = r
if not n >= 10:
    print((r + 100 * (10 - n)))
else:
    print(r)
