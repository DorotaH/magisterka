# -*- coding: utf-8 -*-
"""
Created on Fri Sep 18 10:04:50 2020

@author: liang
"""

N, A = int(input()), [int(x) - 1 for x in input().split()]
ans = sum(A, 0)
print(ans)
