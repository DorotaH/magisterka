import re
import math
import decimal
import bisect


def read():
    return input().strip()


def iread():
    return int(input().strip())


def viread():
    return list(map(int, input().strip().split()))


# code goes here
from collections import deque

n, k = viread()
d = deque(viread())
# print(d)
solved = 0
while len(d) > 0 and (d[0] <= k or d[-1] <= k):
    if k >= d[0]:
        d.popleft()
        solved = solved + 1
    elif k >= d[-1]:
        d.pop()
        solved = solved + 1
    # print(d)
print(solved)
