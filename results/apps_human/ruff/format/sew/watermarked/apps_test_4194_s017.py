#!/usr/bin/env python3
n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = n - sum(a, 0)

if not ans < 0:
    print(ans)
else:
    print("-1")
