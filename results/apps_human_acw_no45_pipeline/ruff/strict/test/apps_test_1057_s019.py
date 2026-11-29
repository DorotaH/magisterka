# -*- coding: utf-8 -*-

import math
import collections
import bisect
import heapq
import time
import itertools
import sys

"""
created by shhuan at 2018/12/28 22:46

"""

MOD = 998244353
N = int(input())
S = input()
rem = {S[0], S[-1]}

ans = 0
for v in rem:
    l, r = 0, N - 1
    while l < N and S[l] == v:
        l += 1

    while 0 <= r and S[r] == v:
        r -= 1

    ans += (N - 1) * N // 2 if l > r else (l + 1) * (N - r)
    ans %= MOD
ans = (MOD + ans - len(rem) + 1) % MOD
print(ans)
