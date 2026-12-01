# find a cycle
def find_cycle(g):
    n = len(g)
    used = [0] * n  # 0:not yet 1: visiting 2: visited
    for v in range(n):  # 各点でDFS
        if used[v] == 2:
            continue
        # 初期化
        stack = [v]
        hist = []  # 履歴
        while stack:
            v = stack[-1]
            if 1 == used[v]:
                used[v] = 2  # 帰りがけの状態に
                stack.pop()
                hist.pop()
                continue
            hist.append(v)
            used[v] = 1  # 行きがけの状態に
            for c in g[v]:
                if 2 == used[c]:
                    continue
                elif 1 == used[c]:  # cを始点とするサイクル発見！
                    return hist[hist.index(c) :]
                else:
                    stack.append(c)
    return None


def find_minimal_cycle(g, cycle):
    n = len(g)
    is_in_cycle = [0] * n  # サイクルに使われているか
    nxt = [-1] * n  # 次の頂点

    l = len(cycle)
    for i, c in enumerate(cycle):
        is_in_cycle[c] = 1
        nxt[c] = cycle[i + 1 - l]

    # 極小サイクルを求める
    for v in cycle:
        if is_in_cycle[v]:
            for c in g[v]:
                if 1 == is_in_cycle[c]:  # もしショートカット v -> c があれば
                    v0 = nxt[v]  # 以下サイクルのうち v から c までを削除
                    while v0 != c:
                        is_in_cycle[v0] = 0
                        v0 = nxt[v0]
                    nxt[v] = c  # nxt を繋ぎ直す

    # 極小サイクルの出力
    i = is_in_cycle.index(1)
    v, hist = nxt[i], [i]  # 履歴
    while i != v:
        hist.append(v)
        v = nxt[v]
    return hist


#########################################################

##########################################################
# coding: utf-8
# Your code here!

import sys

sys.setrecursionlimit(pow(10, 6))
readline = sys.stdin.readline

n, m = [int(i) for i in readline().split()]
g = [[] for _ in range(0, n)]

for _ in range(0, m):
    a, b = [int(i) - 1 for i in readline().split()]
    g[a].append(b)

cycle = find_cycle(g)

if cycle == None:
    print((-1))
else:
    res = find_minimal_cycle(g, cycle)
    print((len(res)))
    for i in res:
        print((1 + i))
