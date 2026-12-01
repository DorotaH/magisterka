r, c, n, k = list(map(int, input().split()))

board = [[0 for _ in range(c)] for _ in range(r)]
for _ in range(n):
    x, y = [int(x) - 1 for x in input().split()]
    board[x][y] = 1

photos = 0
for x1 in range(r):
    for y1 in range(c):
        for x2 in range(x1, r):
            for y2 in range(y1, c):
                s = sum(sum(board[row][y1 : y2 + 1]) for row in range(x1, x2 + 1))
                if k <= s:
                    photos += 1

print(photos)
