import sys

sys.setrecursionlimit(10**7)


def MI():
    return list(map(int, sys.stdin.readline().rstrip().split()))


def LS2():
    return list(sys.stdin.readline().rstrip())


from collections import deque


class Dinic:
    def __init__(self, N, inf):
        self.N = N
        self.inf = inf
        self.G = [[] for _ in range(N)]
        self.level = [0] * N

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

    def bfs(self, s):
        self.level = self.N * [-1]
        deq = deque([s])
        self.level[s] = 0
        while deq:
            v = deq.pop()
            lv = self.level[v] + 1
            for w, cap, _ in self.G[v]:
                if 0 < cap and self.level[w] == -1:
                    self.level[w] = lv
                    deq.appendleft(w)

    def dfs(self, v, t, f):
        if v == t:
            return f
        for e in self.iter[v]:
            w, cap, rev = e
            if 0 < cap and self.level[v] < self.level[w]:
                d = self.dfs(w, t, min(f, cap))
                if 0 < d:
                    e[1] -= d
                    rev[1] += d
                    return d
        return 0

    def flow(self, s, t):
        flow = 0
        while True:
            self.bfs(s)
            if self.level[t] == -1:
                return flow
            (*self.iter,) = list(map(iter, self.G))
            f = self.inf
            while 0 < f:
                f = self.dfs(s, t, self.inf)
                flow += f


H, W = MI()
inf = 10**5
Di = Dinic(W + H + 2, inf)
s, t = W + H, W + H + 1
for i in range(H):
    S = LS2()
    for j in range(W):
        if S[j] == "S":
            Di.add_edge(s, i, inf)
            Di.add_edge(s, H + j, inf)
        elif S[j] == "T":
            Di.add_edge(i, t, inf)
            Di.add_edge(H + j, t, inf)
        elif S[j] == "o":
            Di.add_edge(i, H + j, 1)
            Di.add_edge(H + j, i, 1)

ans = Di.flow(s, t)
print((ans if inf > ans else -1))
