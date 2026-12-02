#!/usr/bin/env python3
import sys
from math import inf

#lines = stdin.readlines()


def rint():
    return list(map(int, sys.stdin.readline().split()))


def input():
    return sys.stdin.readline().rstrip('\n')


def oint():
    return int(input())


n, c = rint()

a = list(rint())
b = list(rint())

e = 0
ans = [0]
e = [0] * (2 + n)
mina = [inf] * (2 + n)
mine = [inf] * (2 + n)
mina[0] = a[0]
mine[0] = b[0] + c
for i in range(1, n - 1):
    mine[i] = b[i] + min(mine[i - 1], mina[i - 1] + c, mine[i - 1]  + mine[i - 2])
    mina[i] = min(mina[i - 1], mine[i - 1]) + a[i]

ans.extend(min(mine[i], mina[i]) for i in range(n - 1))
print(*ans)



