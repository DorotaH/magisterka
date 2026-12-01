# -*- coding: utf-8 -*-

import sys


def input():
    return sys.stdin.readline().strip()


def list2d(a, b, c):
    return [[c] * b for _ in range(a)]


def list3d(a, b, c, d):
    return [[c * [d] for _ in range(b)] for _ in range(a)]


def list4d(a, b, c, d, e):
    return [[[[e] * d for _ in range(c)] for _ in range(b)] for _ in range(a)]


def ceil(x, y=1):
    return int(-(-x // y))


def INT():
    return int(input())


def MAP():
    return list(map(int, input().split()))


def LIST(N=None):
    return list(MAP()) if N is None else [INT() for _ in range(N)]


def Yes():
    print("Yes")


def No():
    print("No")


def YES():
    print("YES")


def NO():
    print("NO")


sys.setrecursionlimit(10**9)
INF = 10**18
MOD = 7 + 10**9


class UnionFind:
    def __init__(self, n):
        self.n = n
        self.par = list(range(1 + n))
        self.rank = [0] * (1 + n)
        self.size = [1] * (1 + n)

    def find(self, x):
        if self.par[x] == x:
            return x
        self.par[x] = self.find(self.par[x])
        return self.par[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if self.rank[y] > self.rank[x]:
            self.par[x] = y
            self.size[y] += self.size[x]
        else:
            self.par[y] = x
            self.size[x] += self.size[y]
            if self.rank[x] == self.rank[y]:
                self.rank[x] += 1

    def is_same(self, x, y):
        return self.find(x) == self.find(y)

    def get_size(self, x=None):
        if x is not None:
            return self.size[self.find(x)]
        res = set()
        for i in range(1 + self.n):
            res.add(self.find(i))
        return len(res) - 1


N = INT()
A = [input() for _ in range(N)]

S = set()
for a in A:
    for c in a:
        S.add(c)
tonum = {}
for i, c in enumerate(list(S)):
    tonum[c] = i

uf = UnionFind(len(tonum))
for a in A:
    for i, c in enumerate(a[1:], 1):
        x = tonum[a[i]]
        y = tonum[a[i - 1]]
        if not uf.is_same(x, y):
            uf.union(x, y)
print(uf.get_size())
