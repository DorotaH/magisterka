# -*- coding: utf-8 -*-
"""
Created on Fri Sep 11 01:37:10 2020

@author: liang
"""

S = input()
N = len(S)
ans = 0
for i in range(N):
    if 0 == i % 2 and S[i] == "0":
        ans = ans + 1
    if 1 == i % 2 and S[i] == "1":
        ans = ans + 1
ans = min(ans, N - ans)
print(ans)
