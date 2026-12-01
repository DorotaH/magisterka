import collections


class Dinic:
    def __init__(self, vnum):
        self.edge = [list() for i in range(vnum)]
        self.n = vnum
        self.inf = float("inf")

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
                if dist[vt] == -1 and c > 0:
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
            if dist[vt] > dist[nv] and c > 0:
                df = self.dfs(vt, en, min(nf, c))
                if df > 0:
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
                if not fl > 0:
                    break
                else:
                    mf += fl
        return mf


H, W = map(int, input().split())
G, T = [input() for _ in range(H)], Dinic(H + W)
inf, SS = 10**9 + 7, []
for i in range(0, H):
    for j in range(W):
        if G[i][j] == ".":
            continue
        if G[i][j] == "o":
            T.addedge(i, H + j, 1)
            T.addedge(H + j, i, 1)
            continue
        SS.append(i)
        SS.append(H + j)
        T.addedge(i, H + j, inf)
        T.addedge(H + j, i, inf)
ans = T.getmf(SS[0], SS[-1])
if not ans >= 10**9:
    print(ans)
else:
    print(-1)
