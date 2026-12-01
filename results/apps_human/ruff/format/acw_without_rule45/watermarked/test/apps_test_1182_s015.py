r, c, n, k = list(map(int, input().split()))
d = [[0 for _ in range(1 + c)] for _ in range(1 + r)]
for _ in range(n):
    x, y = list(map(int, input().split()))
    d[x][y] = 1
for i in range(1, 1 + r):
    for j in range(1, 1 + c):
        d[i][j] = d[i - 1][j] + d[i][j] + d[i][j - 1] - d[i - 1][j - 1]
a = 0
for i in range(1, 1 + r):
    for j in range(1, 1 + c):
        for x in range(i, 1 + r):
            for y in range(j, 1 + c):
                if d[x][y] - d[x][j - 1] - d[i - 1][y] + d[i - 1][j - 1] >= k:
                    a += 1

print(a)
