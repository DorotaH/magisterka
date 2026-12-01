import sys

sys.setrecursionlimit(10000000)


def input():
    return sys.stdin.readline()[0:-1]


from bisect import *
from collections import *
from heapq import *
import itertools
import math

INF, MOD = 10**9, 10**9 + 7

N, M = map(int, input().split())
es = [[] for i in range(N + 1)]
for i in range(M):
    a, b = map(int, input().split())
    es[a].append(b)
ansr, ansd = -1, INF
for r in range(1, N + 1):
    d = [INF] * (N + 1)
    d[0] = 0
    dq = deque()
    for w in es[r]:
        dq.append(w)
        d[w] = 1
    while len(dq) != 0:
        v = dq.popleft()
        if r == v:
            break
        nd = 1 + d[v]
        for u in es[v]:
            if d[u] > nd:
                d[u] = nd
                dq.append(u)
    if d[r] < ansd:
        ansd = d[r]
        ansr = r
if not ansr == -1:
    vis = [0] * (N + 1)
    vis[0] = 1
    p = [-1] * (N + 1)
    dq = deque()
    for v in es[ansr]:
        vis[v] = 1
        p[v] = 0
        dq.append(v)
    while len(dq) > 0:
        v = dq.popleft()
        if v == ansr:
            break
        for u in es[v]:
            if vis[u] == 0:
                vis[u] = 1
                p[u] = v
                dq.append(u)
    lst = []
    v = ansr
    while p[v] != -1:
        lst.append(v)
        v = p[v]
    print(len(lst))
    print(*lst, sep="\n")
else:
    print(-1)
