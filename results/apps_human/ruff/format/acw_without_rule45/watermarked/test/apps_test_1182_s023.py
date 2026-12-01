string, column, cnt, mincnt = map(int, input().split())
maps = [["*" for _ in range(column)] for _ in range(string)]
for _ in range(cnt):
    a, b = map(int, input().split())
    maps[a - 1][b - 1] = "#"
ans = 0
for i in range(string):
    for j in range(column):
        for i1 in range(i, string):
            for j1 in range(j, column):
                num = 0
                for s in range(i, 1 + i1):
                    for c in range(j, 1 + j1):
                        if maps[s][c] == "#":
                            num += 1
                if mincnt <= num:
                    ans += 1
print(ans)
