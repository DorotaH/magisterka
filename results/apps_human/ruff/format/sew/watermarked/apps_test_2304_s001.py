import sys
import math
import collections
import bisect
import itertools

# import numpy as np

sys.setrecursionlimit(10**7)
INF, MOD = 10**16, 10**9 + 7
# MOD = 998244353

ni, ns = (
    lambda: int(sys.stdin.readline().rstrip()),
    lambda: list(map(int, sys.stdin.readline().rstrip().split())),
)
na, na1 = (
    lambda: list(map(int, sys.stdin.readline().rstrip().split())),
    lambda: list([int(x) - 1 for x in sys.stdin.readline().rstrip().split()]),
)


# ===CODE===


def main():
    n, m = ns()
    e = [list() for _ in range(0, n)]
    for _ in range(0, m):
        l, r, d = ns()
        l, r = l - 1, r - 1
        e[l].append([r, d])
        e[r].append([l, -d])

    visited, dist_mat = [False] * n, [INF] * n

    for i in range(0, n):
        if visited[i]:
            continue
        que = collections.deque()
        que.append([i, 0])
        visited[i] = True
        dist_mat[i] = 0
        while que:
            idx, dist = que.popleft()
            for ei, di in e[idx]:
                if visited[ei]:
                    if dist + di == dist_mat[ei]:
                        continue
                    else:
                        print("No")
                        return
                else:
                    visited[ei] = True
                    dist_mat[ei] = dist + di
                    que.append([ei, dist + di])

    print("Yes")


def __starting_point():
    main()


__starting_point()
