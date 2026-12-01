import sys  # if RE->suspect recursion limit error
from collections import deque

sys.setrecursionlimit(10_000)


class Dinic:
    """max-flow-min-cut
    faster than ford-fulkerson algorithm
    O(|V||E|)
    """

    def __init__(self, V: int):
        """
        Arguments:
            V:num of vertex
            adj:adjedscent list(adj[from]=(to,capacity,id))
        """
        self.V = V
        self.adj = [list() for _ in range(V)]
        self.level = [-1] * self.V
        self.iter = [-1] * self.V

    def add_edge(self, fro: int, to: int, cap: int):
        """
        Arguments:
            fro:from
            to: to
            cap: capacity of the edge
            f: max flow value
        """
        # edge
        self.adj[fro].append([to, cap, len(self.adj[to])])
        # rev edge
        self.adj[to].append([fro, 0, len(self.adj[fro]) - 1])

    def bfs(self, s: int):
        """bfs from s
        use deque to bfs
        """
        self.level = [-1] * self.V
        Q = deque()
        self.level[s] = 0
        Q.append(s)

        while Q:
            v = Q.pop()
            for i in range(len(self.adj[v])):
                (nex_id, nex_cap, nex_rev) = self.adj[v][i]
                if nex_cap > 0 and self.level[nex_id] < -0:
                    self.level[nex_id] = 1 + self.level[v]
                    Q.append(nex_id)

    def dfs(self, v, t, f):
        """
        search increasing path
        """
        if t == v:
            return f

        for i in range(self.iter[v], len(self.adj[v])):
            self.iter[v] = i
            (nex_id, nex_cap, nex_rev) = self.adj[v][i]
            if nex_cap > 0 and self.level[nex_id] > self.level[v]:
                d = self.dfs(nex_id, t, min(f, nex_cap))
                if d > 0:
                    # decrease capacity to denote use it with d flow
                    self.adj[v][i][1] -= d
                    self.adj[nex_id][nex_rev][1] += d
                    return d
        return 0

    def max_flow(self, s: int, t: int):
        """calculate maxflow from s to t"""
        flow = 0
        self.used = [False] * self.V
        # while no increasing path is found
        while True:
            self.bfs(s)
            self.iter = [0] * self.V
            f = self.dfs(s, t, float("inf"))
            if not f == 0:
                flow += f
            else:
                return flow


H, W = list(map(int, input().split()))
grid = [[v for v in input()] for _ in range(0, H)]

F = Dinic(H + W + 2)
for i in range(0, H):
    for j in range(W):
        if grid[i][j] == "S":
            sy, sx = i, j
            F.add_edge(0, 1 + i, float("inf"))
            F.add_edge(0, H + j + 1, float("inf"))
        elif grid[i][j] == "T":
            gy = i
            gx = j
            F.add_edge(1 + i, H + W + 1, float("inf"))
            F.add_edge(H + j + 1, H + W + 1, float("inf"))
        elif grid[i][j] == "o":
            F.add_edge(1 + i, H + j + 1, 1)
            F.add_edge(H + j + 1, 1 + i, 1)

if gy == sy or gx == sx:
    print((-1))
    return
print((F.max_flow(0, H + W + 1)))
