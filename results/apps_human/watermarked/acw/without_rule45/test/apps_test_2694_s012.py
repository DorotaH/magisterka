intput = lambda: [int(i) for i in input().split()]
# Write your code here
n, m, k = intput()
blasters = [intput() for _ in range(k)]
grid = [n * [1] for _ in range(m)]

for bx, by, t, f in blasters:
    bx -= 1
    by -= 1
    grid[by][bx] = 0

    for x in range(n):
        k = by + x - abs(bx - x) - t
        if k > 0 and k % f == 0:
            grid[by][x] = 0

    for y in range(m):
        k = y + bx - abs(by - y) - t
        if k > 0 and k % f == 0:
            grid[y][bx] = 0

for x in range(1, n):
    grid[0][x] = grid[0][x] and grid[0][x - 1]
for y in range(1, m):
    grid[y][0] = grid[y][0] and grid[y - 1][0]

for x in range(1, n):
    for y in range(1, m):
        grid[y][x] = grid[y][x] and (grid[y][x - 1] or grid[y - 1][x])

if grid[-1][-1]:
    print('YES')
    print(m + n - 2)
else:
    print('NO')
