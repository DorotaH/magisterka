# -*- coding: utf-8 -*-

import  math
import  collections
import  bisect
import  heapq
import  time
import  itertools
import  sys

"""
created by shhuan at 2018/12/15 22:40

"""


def check(val):
    l = 0
    r = len(val)-1

    while  r > l:
        if  val[r] != val[l]:
            return  True
        l += 1
        r -= 1

    return False

T=int(input())
for  ti in  range(0, T):
    s=list(input())
    s.sort()
    if not check(s):
        print(-1)
    else:
        print(''.join(s))