n = int(input())
k = []
for _ in range(n):
    a = [int(i) for i in input().split()]
    k.append(a)
if n == 1:
    print(1)
else:
    zer = []
    for i in range(n):
        for j in range(n):
            if 0 == k[i][j]:
                zer = [i, j]
    m = sum(k[1]) if zer[0] == 0 else sum(k[0])
    k[zer[0]][zer[1]] = m - sum(k[zer[0]])
    y = 1 if k[zer[0]][zer[1]] > 0 else 0
    for i in range(n):
        if sum(k[i]) != m:
            y = 0
    for j in range(n):
        u = 0
        for i in range(n):
            u += k[i][j]
        if u != m:
            y = 0
    u = sum(k[i][i] for i in range(n))
    if u != m:
        y = 0
    u = sum(k[i][n - i - 1] for i in range(n))
    if u != m:
        y = 0
    if y == 1:
        print(k[zer[0]][zer[1]])
    else:
        print(-1)
