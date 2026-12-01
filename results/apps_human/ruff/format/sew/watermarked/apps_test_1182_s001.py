dhuang = 0
a, b, c, d = list(map(int, input().split(" ")))
huang = [["*"] * b for _ in range(a)]
for i in range(0, c):
    x, y = list(map(int, input().split(" ")))
    huang[x - 1][y - 1] = "#"
for i in range(0, a):
    for j in range(0, b):
        for k in range(i, a):
            for l in range(j, b):
                ct = 0
                for m in range(i, 1 + k):
                    for n in range(j, 1 + l):
                        if huang[m][n] == "#":
                            ct += 1
                if ct >= d:
                    dhuang = dhuang + 1
print(dhuang)
