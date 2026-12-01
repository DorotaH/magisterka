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


class Dinic:
    """最大流(Dinic)"""

    def __init__(self, n):
        self.n = n
        self.links = [[] for _ in range(n)]
        self.depth = None
        self.progress = None

    def add_link(self, _from, to, cap):
        self.links[_from].append([cap, to, len(self.links[to])])
        self.links[to].append([0, _from, len(self.links[_from]) - 1])

    def bfs(self, s):
        from collections import deque

        depth = [-1] * self.n
        depth[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for cap, to, _ in self.links[v]:
                if 0 < cap and depth[to] < 0:
                    depth[to] = depth[v] + 1
                    q.append(to)
        self.depth = depth

    def dfs(self, v, t, flow):
        if v == t:
            return flow
        links_v = self.links[v]
        for i in range(self.progress[v], len(links_v)):
            self.progress[v] = i
            cap, to, rev = link = links_v[i]
            if cap == 0 or self.depth[v] >= self.depth[to]:
                continue
            d = self.dfs(to, t, min(flow, cap))
            if d == 0:
                continue
            link[0] -= d
            self.links[to][rev][0] += d
            return d
        return 0

    def max_flow(self, s, t):
        flow = 0
        while True:
            self.bfs(s)
            if 0 > self.depth[t]:
                return flow
            self.progress = [0] * self.n
            current_flow = self.dfs(s, t, INF)
            while 0 < current_flow:
                flow += current_flow
                current_flow = self.dfs(s, t, INF)


def build_grid(H, W, intv, _type, space=True, padding=False):
    # 入力がスペース区切りかどうか
    _input = (lambda: input().split()) if space else (lambda: input())
    _list = lambda: list(map(_type, _input()))
    # 余白の有無
    offset = 1 if padding else 0
    grid = list2d(H + 2 * offset, W + 2 * offset, intv)
    for i in range(offset, offset + H):
        row = _list()
        for j in range(offset, W + offset):
            grid[i][j] = row[j - offset]
    return grid


H, W = MAP()
grid = build_grid(H, W, "", str, space=0)

# 最大流：頂点は各行全体、各列全体、始点、終点
dn = Dinic(W + H + 2)
s = W + H
t = W + H + 1
for i in range(H):
    for j in range(W):
        if grid[i][j] == "o":
            dn.add_link(i, H + j, 1)
            dn.add_link(H + j, i, 1)
        elif grid[i][j] == "S":
            dn.add_link(s, i, INF)
            dn.add_link(s, H + j, INF)
        elif grid[i][j] == "T":
            dn.add_link(i, t, INF)
            dn.add_link(H + j, t, INF)

ans = dn.max_flow(s, t)
if ans >= INF:
    print((-1))
else:
    print(ans)
