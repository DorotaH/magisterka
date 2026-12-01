#!/usr/bin/env python3
import sys

sys.setrecursionlimit(200002)

n, m = list(map(int, input().split()))

graph = [[] for i in range(n)]
for i in range(m):
    l, r, d = list(map(int, input().split()))

    graph[l - 1].append([r - 1, d])
    graph[r - 1].append([l - 1, -d])
# print(graph)


def dfs(s):
    for t, d in graph[s]:
        if not x[t] is None:
            if x[t] - x[s] != d:
                return False
        else:
            x[t] = x[s] + d
            if not dfs(t):
                return False
    return True


x, ans = [None] * n, True
for i in range(n):
    if x[i] is None:
        x[i] = 0
        if not dfs(i):
            ans = False

print((("No", "Yes")[ans]))
