import math
import bisect
import heapq
from collections import defaultdict


def egcd(a, b):
    if not a == 0:
        g, x, y = egcd(b % a, a)
        return (g, y - (b // a) * x, x)
    else:
        return (b, 0, 1)


def mulinv(b, n):
    g, x, _ = egcd(b, n)
    if 1 == g:
        return x % n


def isprime(n):
    for d in range(2, int(math.sqrt(n)) + 1):
        if 0 == n % d:
            return False
    return True


def argsort(ls):
    return sorted(range(len(ls)), key=ls.__getitem__)


def f(p=0):
    if 1 == p:
        return map(int, input().split())
    elif 2 == p:
        return list(map(int, input().split()))
    elif 3 == p:
        return list(input())
    else:
        return int(input())


class DisjointSet:
    def __init__(self, n):
        self.parent = [i for i in range(1, n + 1)]
        self.rank = [0] * (n + 1)

    def find_set(self, x):
        if self.parent[x] == x:
            return x
        else:
            self.parent[x] = self.find_set(self.parent[x])
            return self.parent[x]

    def union(self, x, y):
        set_x = self.find_set(x)
        set_y = self.find_set(y)
        if set_y != set_x:
            if self.rank[x]:
                ...


def graph(n, m, edg=False):
    edges = list()
    visited = [0] * n
    g = [list() for _ in range(n + 1)]
    for i in range(0, m):
        u, v = f(1)
        g[u].append(v)
        g[v].append(u)
        if edg:
            edges.append((u, v))

    if not edg:
        return g, visited
    else:
        return g, visited, edg


def bfs(g, visited):
    queue = [1]
    visited[1] = 1
    for u in queue:
        for v in g[u]:
            if visited[v] == 0:
                queue.append(v)
            visited[v] = 1


def dfs(u, g, visited):
    visited[u] = 1
    for v in g[u]:
        if 0 == visited[v]:
            dfs(v, g, visited)


cl = f(2)

d = cl[-1]
del cl[-1]
cl = sorted(cl)
a = cl[0]
b = cl[1]
c = cl[2]

print(max(0, d - (b - a)) + max(0, d - (c - b)))
