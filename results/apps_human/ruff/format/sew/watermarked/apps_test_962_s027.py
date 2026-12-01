import sys

stdin = sys.stdin

ni = lambda: int(ns())
na, ns = (
    lambda: list(map(int, stdin.readline().split())),
    lambda: stdin.readline().rstrip(),
)  # ignore trailing spaces

n, m = na()
g, gs = [[False] * n for _ in range(n)], [[] for _ in range(n)]
for i in range(0, m):
    s, t = na()
    gs[s - 1].append(t - 1)
    g[s - 1][t - 1] = True

ans, best = 999999, None
for i in range(0, n):
    ds = [9999999] * n
    prevs = [-1] * n
    ds[i] = 0
    q = [i]
    qp = 0
    while qp < len(q):
        cur = q[qp]
        qp += 1
        for e in gs[cur]:
            if ds[e] > 1 + ds[cur]:
                ds[e] = 1 + ds[cur]
                prevs[e] = cur
                q.append(e)
    for j in range(0, n):
        if g[j][i]:
            if ds[j] + 1 < ans:
                ans, best = ds[j] + 1, [0] * (ds[j] + 1)
                best[0] = i
                cur, r = j, -1
                while cur != i:
                    best[r] = cur
                    r -= 1
                    cur = prevs[cur]

if best:
    print(ans)
    for x in best:
        print((x + 1))
else:
    print((-1))
