import sys
import io, os

input = sys.stdin.buffer.readline
# input = io.BytesIO(os.read(0,os.fstat(0).st_size)).readline

n, m = map(int, input().split())
g = [[] for _ in range(n)]
edge = []
for _ in range(m):
    a, b = map(int, input().split())
    a, b = a - 1, b - 1
    g[a].append(b)
    edge.append((a, b))

from collections import deque

INF = 10**18
temp = INF
for a, b in edge:
    q = deque([])
    q.append(b)
    visit = [INF] * n
    visit[b] = 0
    par = [-1] * n
    while q:
        v = q.popleft()
        for u in g[v]:
            if visit[u] == INF:
                visit[u] = 1 + visit[v]
                par[u] = v
                q.append(u)
    if 1 + visit[a] <= temp:
        v = a
        ans = [1 + v]
        while par[v] != -1:
            v = par[v]
            ans.append(1 + v)
        temp = 1 + visit[a]

if temp != INF and ans:
    print(len(ans))
    print(*ans, sep="\n")
else:
    print(-1)
