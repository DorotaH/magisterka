r, c, n, k = map(int, input().split())
g, v = [[False] * c for _ in range(r)], 0
for _ in range(n):
    x, y = map(int, input().split())
    g[x - 1][y - 1] = True
for a in range(r):
    for b in range(c):
        for e in range(a, r):
            for f in range(b, c):
                x = sum(g[i][j] for i in range(a, 1 + e) for j in range(b, 1 + f))
                if k <= x:
                    v += 1
print(v)
