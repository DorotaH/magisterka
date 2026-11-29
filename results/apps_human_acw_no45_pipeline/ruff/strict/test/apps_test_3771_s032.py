import sys

sys.setrecursionlimit(1000000)


def FF(E, s, t):
    NN = W + H + 2
    G = [[] for _ in range(NN)]
    for a, b, f in E:
        G[a].append([b, f, len(G[b])])
        G[b].append([a, 0, len(G[a]) - 1])

    def dfs(s, t, f):
        if s == t:
            return f
        used[s] = 1
        for i, (b, _f, r) in enumerate(G[s]):
            if used[b] or _f == 0:
                continue
            d = dfs(b, t, min(f, _f))
            if 0 < d:
                G[s][i][1] -= d
                G[b][r][1] += d
                return d
        return 0

    flow = 0
    while 1:
        used = [0] * NN
        f = dfs(s, t, 10**100)
        if f == 0:
            return flow
        flow += f


E = []

H, W = list(map(int, input().split()))
for i in range(H):
    A = input()
    for j in range(W):
        if A[j] == "o":
            E.extend(((i, H + j, 1), (H + j, i, 1)))
        elif A[j] == "S":
            S = (i, H + j)
        elif A[j] == "T":
            T = (i, H + j)
E.extend(
    (
        (W + H, S[0], 10**6),
        (W + H, S[1], 10**6),
        (T[0], W + H + 1, 10**6),
        (T[1], W + H + 1, 10**6),
    )
)
ff = FF(E, W + H, W + H + 1)
print((ff if 10**6 > ff else -1))
