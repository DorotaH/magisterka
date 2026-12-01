# -*- coding: utf-8 -*-
"""
Created on Wed Sep 30 02:12:31 2020

@author: liang
"""


S = input()
ans = sum(bool(S[i] != S[i + 1])
      for i in range(len(S) - 1))
print(ans)
