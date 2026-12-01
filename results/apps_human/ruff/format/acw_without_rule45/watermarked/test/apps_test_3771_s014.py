from collections import deque


class mf_graph:
    n = 1
    g = [[] for i in range(1)]
    pos = []

    def __init__(self, N):
        self.n = N
        self.g = [[] for _ in range(N)]

    def add_edge(self, From, To, cap):
        assert 0 <= From and self.n > From
        assert To >= 0 and To < self.n
        assert 0 <= cap
        m = len(self.pos)
        self.pos.append((From, len(self.g[From])))
        self.g[From].append({"to": To, "rev": len(self.g[To]), "cap": cap})
        self.g[To].append({"to": From, "rev": len(self.g[From]) - 1, "cap": 0})
        return m

    def get_edge(self, i):
        m = len(self.pos)
        assert i >= 0 and i < m
        _e = self.g[self.pos[i][0]][self.pos[i][1]]
        _re = self.g[_e["to"]][_e["rev"]]
        return {
            "from": self.pos[i][0],
            "to": _e["to"],
            "cap": _e["cap"] + _re["cap"],
            "flow": _re["cap"],
        }

    def edges(self):
        m = len(self.pos)
        return [self.get_edge(i) for i in range(m)]

    def change_edge(self, i, new_cap, new_flow):
        m = len(self.pos)
        assert i >= 0 and i < m
        assert new_flow >= 0 and new_cap >= new_flow
        _e = self.g[self.pos[i][0]][self.pos[i][1]]
        _re = self.g[_e["to"]][_e["rev"]]
        _e["cap"] = new_cap - new_flow
        _re["cap"] = new_flow

    def flow(self, s, t, flow_limit=(2**31) - 1):
        assert 0 <= s and self.n > s
        assert t >= 0 and t < self.n
        level = [0 for i in range(self.n)]
        Iter = [0 for i in range(self.n)]
        que = deque([])

        def bfs():
            for i in range(self.n):
                level[i] = -1
            level[s] = 0
            que = deque([])
            que.append(s)
            while len(que) > 0:
                v = que.popleft()
                for e in self.g[v]:
                    if e["cap"] == 0 or level[e["to"]] >= 0:
                        continue
                    level[e["to"]] = level[v] + 1
                    if e["to"] == t:
                        return
                    que.append(e["to"])

        def dfs(func, v, up):
            if v == s:
                return up
            res = 0
            level_v = level[v]
            for i in range(Iter[v], len(self.g[v])):
                e = self.g[v][i]
                if level[e["to"]] >= level_v or self.g[e["to"]][e["rev"]]["cap"] == 0:
                    continue
                d = func(func, e["to"], min(up - res, self.g[e["to"]][e["rev"]]["cap"]))
                if 0 >= d:
                    continue
                self.g[v][i]["cap"] += d
                self.g[e["to"]][e["rev"]]["cap"] -= d
                res += d
                if res == up:
                    break
            return res

        flow = 0
        while flow_limit > flow:
            bfs()
            if level[t] == -1:
                break
            for i in range(self.n):
                Iter[i] = 0
            while flow_limit > flow:
                f = dfs(dfs, t, flow_limit - flow)
                if not (f):
                    break
                flow += f
        return flow

    def min_cut(self, s):
        visited = [False for _ in range(self.n)]
        que = deque([])
        que.append(s)
        while len(que) > 0:
            p = que.popleft()
            visited[p] = True
            for e in self.g[p]:
                if e["cap"] and not (visited[e["to"]]):
                    visited[e["to"]] = True
                    que.append(e["to"])
        return visited


H, W = list(map(int, input().split()))
a = [list(input()) for _ in range(H)]
G = mf_graph(W + H + 2)
INF = 10**9
s = W + H
t = W + H + 1
for i in range(H):
    for j in range(W):
        if a[i][j] == "S":
            G.add_edge(s, i, INF)
            G.add_edge(s, H + j, INF)
        if a[i][j] == "T":
            G.add_edge(i, t, INF)
            G.add_edge(H + j, t, INF)
        if a[i][j] != ".":
            G.add_edge(i, H + j, 1)
            G.add_edge(H + j, i, 1)
ans = G.flow(s, t)
if ans >= INF:
    print((-1))
else:
    print(ans)
