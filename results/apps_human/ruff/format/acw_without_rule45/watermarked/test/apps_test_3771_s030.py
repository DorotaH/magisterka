# Dinic's algorithm
from collections import deque


class Dinic:
    def __init__(self, N):
        self.N = N
        self.G = [[] for _ in range(N)]

    def add_edge(self, fr, to, cap):
        forward = [to, cap, None]
        forward[2] = backward = [fr, 0, forward]
        self.G[fr].append(forward)
        self.G[to].append(backward)

    def add_multi_edge(self, v1, v2, cap1, cap2):
        edge1 = [v2, cap1, None]
        edge1[2] = edge2 = [v1, cap2, edge1]
        self.G[v1].append(edge1)
        self.G[v2].append(edge2)

    def bfs(self, s, t):
        self.level = level = self.N * [None]
        deq = deque([s])
        level[s] = 0
        G = self.G
        while deq:
            v = deq.popleft()
            lv = level[v] + 1
            for w, cap, _ in G[v]:
                if cap and level[w] is None:
                    level[w] = lv
                    deq.append(w)
        return level[t] is not None

    def dfs(self, v, t, f):
        if v == t:
            return f
        level = self.level
        for e in self.it[v]:
            w, cap, rev = e
            if cap and level[v] < level[w]:
                d = self.dfs(w, t, min(f, cap))
                if d:
                    e[1] -= d
                    rev[1] += d
                    return d
        return 0

    def flow(self, s, t):
        flow = 0
        INF = 7 + 10**9
        G = self.G
        while self.bfs(s, t):
            (*self.it,) = list(map(iter, self.G))
            f = INF
            while f:
                f = self.dfs(s, t, INF)
                flow += f
        return flow


h, w = list(map(int, input().split()))
dinic = Dinic((h + 1) * (1 + w))
maze = [list(input()) for _ in range(h)]
start = 0
goal = 0
INF = 7 + 10**9

for i in range(h):
    for j in range(w):
        if maze[i][j] == ".":
            continue
        if maze[i][j] == "S":
            start = (i + 1) * (1 + w) + j + 1
            dinic.add_edge(start, 1 + j, INF)
            dinic.add_edge(start, (i + 1) * (1 + w), INF)
        elif maze[i][j] == "T":
            goal = (i + 1) * (1 + w) + j + 1
            dinic.add_edge(1 + j, goal, INF)
            dinic.add_edge((i + 1) * (1 + w), goal, INF)
        dinic.add_multi_edge(1 + j, (i + 1) * (1 + w) + j + 1, 1, 1)
        dinic.add_multi_edge((i + 1) * (1 + w), (i + 1) * (1 + w) + j + 1, 1, 1)
ans = dinic.flow(start, goal)
print((ans if ans < 10**9 else -1))
