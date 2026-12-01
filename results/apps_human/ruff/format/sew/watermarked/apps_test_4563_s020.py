### ----------------
### ここから
### ----------------

import sys
from io import StringIO
import unittest


def yn(b):
    print(("Yes" if 1 == b else "No"))
    return


def resolve():
    readline = sys.stdin.readline

    # a,b,c=map(int, readline().rstrip().split())
    # arr=list(map(int, readline().rstrip().split()))
    n = int(readline())
    for i in range(0, n):
        x, y = list(map(int, readline().rstrip().split()))
        if 0 == i:
            a = x
            b = y
            continue
        start = max(a // x, b // y)
        zz = start - 1
        for z in range(start, 1000 + start):
            if z * x >= a and z * y >= b:
                zz = z
                break
        a, b = x * z, y * z
    print((a + b))
    # ss=readline().rstrip()
    # yn(1)

    return


if "doTest" not in globals():
    resolve()
    return

### ----------------
### ここまで
### ----------------
