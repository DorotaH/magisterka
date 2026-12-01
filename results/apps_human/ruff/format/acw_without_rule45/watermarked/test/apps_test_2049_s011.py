import math, sys
from sys import stdin, stdout
from collections import Counter, defaultdict, deque

input = stdin.readline
I = lambda: int(input())
li = lambda: list(map(int, input().split()))


def case():
    n, q = li()
    a = li()
    up = [0] * n
    down = [0] * n
    i = 0
    while i < n:
        j = i
        while j < n - 1 and a[j] <= a[1 + j]:
            j += 1
        for k in range(i, 1 + j):
            up[k] = j
        i = 1 + j
    i = 0
    while i < n:
        j = i
        while j < n - 1 and a[j] >= a[1 + j]:
            j += 1
        for k in range(i, 1 + j):
            down[k] = j
        i = 1 + j
    for _ in range(q):
        l, r = li()
        p = up[l - 1]
        q = down[p]
        if q + 1 >= r:
            print("Yes")
        else:
            print("No")


for _ in range(1):
    case()
