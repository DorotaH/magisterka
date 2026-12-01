# -*- coding: utf-8 -*-
"""
Created on Sat Sep 12 11:04:24 2020

@author: liang
"""

W, H, x, y = map(int, input().split())

ans = 2 * [0]

ans[0] = W * H / 2
if not (x == W / 2 and y == H / 2):
    ans[1] = 0
else:
    ans[1] = 1
print(" ".join(map(str, ans)))
