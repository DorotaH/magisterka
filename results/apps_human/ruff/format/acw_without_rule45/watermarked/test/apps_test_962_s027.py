import sys

stdin = sys.stdin

ni = lambda: int(ns())
na = lambda: list(map(int, stdin.readline().split()))
ns = lambda: stdin.readline().rstrip()  # ignore trailing spaces

n, m = na()
g = [[False] * n for _ in range(n)]
gs = [[] for _ in range(n)]
for _ in range(m):
    s, t = na()
    gs[s - 1].append(t - 1)
    g[s - 1][t - 1] = True

ans = 999999
best = None
for i in range(n):
    ds = n * [9999999]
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
    for j in range(n):
        if g[j][i] and 1 + ds[j] < ans:
            ans = 1 + ds[j]
            best = [0] * (1 + ds[j])
            best[0] = i
            cur = j
            r = -1
            while cur != i:
                best[r] = cur
                r -= 1
                cur = prevs[cur]

if not best:
    print((-1))
else:
    print(ans)
    for x in best:
        print((1 + x))
