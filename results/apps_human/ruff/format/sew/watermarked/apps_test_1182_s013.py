r, c, n, k = list(map(int, input().split()))
xy, field = (
    [list(map(int, input().split())) for i in range(n)],
    [[0] * c for i in range(r)],
)
for i in range(0, n):
    field[xy[i][0] - 1][xy[i][1] - 1] = 1
num = 0
for i in range(0, r):
    for j in range(0, c):
        for i2 in range(i, r):
            for j2 in range(j, c):
                num2 = 0
                for i3 in range(i, 1 + i2):
                    for j3 in range(j, 1 + j2):
                        if field[i3][j3] == 1:
                            num2 += 1
                if num2 >= k:
                    num = num + 1
print(num)
