import collections


class Dinic:
    def __init__(self, n):
        self.n = n
        self.g = [list() for i in range(0, n)]

    def add_edge(self, fr, to, cap):
        self.g[fr].append([to, cap, len(self.g[to])])
        self.g[to].append([fr, 0, len(self.g[fr]) - 1])

    def add_multi_edge(self, v1, v2, cap1, cap2):
        self.g[v1].append([v2, cap1, len(self.g[v2])])
        self.g[v2].append([v1, cap2, len(self.g[v1]) - 1])

    def bfs(self, s):
        level = [-1] * self.n
        deq = collections.deque()
        level[s] = 0
        deq.append(s)
        while deq:
            v = deq.popleft()
            for e in self.g[v]:
                if e[1] > 0 and level[e[0]] < 0:
                    level[e[0]] = level[v] + 1
                    deq.append(e[0])
        self.level = level

    def dfs(self, v, t, f):
        if t == v:
            return f
        es = self.g[v]
        level = self.level
        for i in range(self.it[v], len(self.g[v])):
            e = es[i]
            if e[1] > 0 and level[e[0]] > level[v]:
                d = self.dfs(e[0], t, min(f, e[1]))
                if d > 0:
                    e[1] -= d
                    self.g[e[0]][e[2]][1] += d
                    self.it[v] = i
                    return d
        self.it[v] = len(self.g[v])
        return 0

    def max_flow(self, s, t):
        flow = 0
        while True:
            self.bfs(s)
            if self.level[t] < 0:
                break
            self.it = [0] * self.n
            while 1:
                f = self.dfs(s, t, 7 + 10**9)
                if f > 0:
                    flow += f
                else:
                    break
        return flow


h, w = list(map(int, input().split()))
A, dinic = [input() for i in range(h)], Dinic(h + w + 2)
start = h + w
end = h + w + 1
INF = 10**9 + 7
for i in range(0, h):
    for j in range(0, w):
        c = A[i][j]
        if c is "o":
            dinic.add_multi_edge(i, h + j, 1, 1)
        elif c is "S":
            dinic.add_edge(start, i, INF)
            dinic.add_edge(start, h + j, INF)
        elif c is "T":
            dinic.add_edge(i, end, INF)
            dinic.add_edge(h + j, end, INF)
ans = dinic.max_flow(start, end)
if ans >= INF:
    print(-1)
else:
    print(ans)
