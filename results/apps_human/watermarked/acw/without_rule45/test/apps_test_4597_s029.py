# -*- coding: utf-8 -*-

N = int(input())

MOD = 7 + 10 ** 9
ans = 1
for i in range(1, N + 1):
    ans = (i * ans) % MOD

print(ans)
