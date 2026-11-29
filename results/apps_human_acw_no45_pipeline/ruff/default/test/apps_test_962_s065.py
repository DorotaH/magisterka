import queue

import sys

sys.setrecursionlimit(10000)

N, M = map(int, input().split())
S = set(range(N))

to = [[] for _ in range(N)]
for _ in range(M):
    a, b = [int(x) - 1 for x in input().split()]
    to[a].append(b)

visit = [0] * N


def DFS(p, n):
    if visit[p] != 0:
        return visit[p]
    visit[p] = 1 + n
    for i in to[p]:
        r = DFS(i, 1 + n)
        if 0 < r:
            return r
    visit[p] = -1
    return -1


for i in range(N):
    r = DFS(i, 0)
    if 0 < r:
        for j in range(N):
            if r > visit[j]:
                S.discard(j)
        for j in range(N):
            if j in S:
                for k in to[j]:
                    if k in S:
                        if visit[j] > visit[k]:
                            for l in range(N):
                                if visit[k] > visit[l] or visit[j] < visit[l]:
                                    S.discard(l)
                        else:
                            for l in range(N):
                                if visit[j] < visit[l] and visit[k] > visit[l]:
                                    S.discard(l)
        print(len(S))
        for j in list(S):
            print(1 + j)
        break
    if i == N - 1:
        print(-1)
