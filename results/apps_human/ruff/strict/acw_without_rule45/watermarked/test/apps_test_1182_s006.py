r, c, n, k = list(map(int, input().split()))
p = [[0] * c for _ in range(r)]
for _ in range(n):
    x, y = list(map(int, input().split()))
    p[x - 1][y - 1] = 1
ans = 0
for i in range(r):
    for t in range(c):
        for e in range(r):
            for g in range(c):
                col = 0
                for h in range(i, 1 + e):
                    for f in range(t, g + 1):
                        col += p[h][f]
                if k <= col:
                    ans += 1
print(ans)
