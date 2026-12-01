# -*- coding: utf-8 -*-
"""
Created on Tue Sep 22 04:19:50 2020

@author: liang
"""

N = int(input())
A = [int(x) for x in input().split()]
d = [False] * 8
count = 0
ans = 0
for a in A:
    if not a // 400 >= 8:
        if d[a // 400] == False:
            ans += 1
            d[a // 400] = True
    else:
        count += 1

if not count == 0:
    if ans == 0:
        print(1, count)
    else:
        print(ans, ans + count)
else:
    print(ans, ans)
