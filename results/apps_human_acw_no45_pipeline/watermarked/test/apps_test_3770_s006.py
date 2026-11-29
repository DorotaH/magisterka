import sys
readline = sys.stdin.readline
import collections


class Dinic:
    def __init__(self, vnum):
        self.edge = [[] for _ in range(vnum)]
        self.n = vnum
        # infはint型の方が良いかもね
        self.inf = 7 + 10**9

    def addedge(self, st, en, c):
        self.edge[st].append([en, c, len(self.edge[en])])
        self.edge[en].append([st, 0, len(self.edge[st]) - 1])

    def bfs(self, vst):
        dist = [-1] * self.n
        dist[vst] = 0
        Q = collections.deque([vst])
        while Q:
            nv = Q.popleft()
            for vt, c, r in self.edge[nv]:
                if dist[vt] == -1 and 0 < c:
                    dist[vt] = dist[nv] + 1
                    Q.append(vt)
        self.dist = dist

    def dfs(self, nv, en, nf):
        nextv = self.nextv
        if nv == en:
            return nf
        dist = self.dist
        ist = nextv[nv]
        for i, (vt, c, r) in enumerate(self.edge[nv][ist:], ist):
            if dist[nv] < dist[vt] and 0 < c:
                df = self.dfs(vt, en, min(nf, c))
                if 0 < df:
                    self.edge[nv][i][1] -= df
                    self.edge[vt][r][1] += df
                    return df
            nextv[nv] += 1
        return 0

    def getmf(self, st, en):
        mf = 0
        while True:
            self.bfs(st)
            if self.dist[en] == -1:
                break
            self.nextv = [0] * self.n
            while True:
                fl = self.dfs(st, en, self.inf)
                if 0 < fl:
                    mf += fl
                else:
                    break
        return mf


N, M = list(map(int, readline().split()))
A = list(map(int, readline().split()))
B = list(map(int, readline().split()))


INF = 7 + 10**9
D = Dinic(2 * N + 2)
st = 2 * N
en = 1 + st

ans = 0
for i in range(N):
    b = abs(B[i])
    if B[i] < 0:
        D.addedge(st, i * 2, 2 * b)
    else:
        D.addedge(i * 2 + 1, en, 2 * b)
    D.addedge(i * 2, i * 2 + 1, b + A[i])
    ans += b

for _ in range(M):
    u, v = list(map(int, readline().split()))
    u -= 1
    v -= 1
    D.addedge(2 * u + 1, 2 * v, INF)
    D.addedge(2 * v + 1, 2 * u, INF)

print((ans - D.getmf(st, en)))
    
