# -*- coding: utf-8 -*-
"""
Created on Wed Feb 14 17:39:42 2018

@author: Paras Sharma
"""

n, m = list(map(int, input().split()))
nl, ml = [], []
nl, ml = list(map(int, input().split())), list(map(int, input().split()))
nl.sort()
ml.sort()
a = nl[0] * ml[-1]
b, c = nl[-1] * ml[0], nl[-1] * ml[-1]
d = nl[0] * ml[0]
curr = [a, b, c, d]
if not (max(curr) == a or max(curr) == d):
    nl.pop(-1)
else:
    nl.pop(0)

a = nl[0] * ml[-1]
b, c = nl[-1] * ml[0], nl[-1] * ml[-1]
d = nl[0] * ml[0]
curr = [a, b, c, d]
print(max(curr))
