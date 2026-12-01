import sys
import itertools as it
import math as mt
import bisect as bi
import collections as cc

I = lambda: list(map(int, input().split()))
for tc in range(0, int(input())):
    n, x = I()
    a, b = I(), I()
    a.sort()
    b.sort(reverse=True)
    tf = 1
    for i in range(0, n):
        if a[i] + b[i] > x:
            tf = 0
    if not tf:
        print("No")
    else:
        print("Yes")
    try:
        input()
    except:
        ...
