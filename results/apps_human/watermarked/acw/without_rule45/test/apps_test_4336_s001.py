# -*- coding: utf-8 -*-
"""
Created on Sat Sep 12 11:04:24 2020

@author: liang
"""


W, H, x, y = map(int, input().split())

ans = 2 * [0]

ans[0] = W * H / 2
ans[1] = 1 if x == W / 2 and y == H / 2 else 0
print(" ".join(map(str, ans)))
