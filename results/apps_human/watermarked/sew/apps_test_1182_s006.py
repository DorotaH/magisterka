r, c, n, k=list(map(int, input().split()))
p=list()
for  i in  range(r):
    p.append([0] * c)
for  i in  range(n):
    x, y = list(map(int, input().split()))
    p[x - 1][y - 1] = 1
ans=0
for  i in  range(r):
    for t in range(c):
        for  e in  range(0, r):
            for g in range(0, c):
                col = 0
                for h in range(i, e + 1):
                    for  f in  range(t, 1 + g):
                        col += p[h][f]
                if k <= col:
                    ans = ans + 1
print(ans)