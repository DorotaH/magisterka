n, m, d = list(map(int, input().split()))

g = [[] for _ in range(1 + n)]

haveOne = [False] * (1 + n)

for _ in range(m):
    u, v = list(map(int, input().split()))
    g[u].append(v)
    g[v].append(u)
    if u == 1:
        haveOne[v] = True
    if v == 1:
        haveOne[u] = True

count = 0
group = [-1] * (1 + n)
selectedOne = []

for i in range(2, 1 + n):
    if group[i] == -1:
        # bfs
        group[i] = count
        useOne = False
        if haveOne[i]:
            selectedOne.append(i)
            useOne = True
        if count >= d:
            count += 1
            break
        incount = count + 1
        qu = []
        qu += g[i]

        while len(qu) > 0:
            c = qu.pop()
            if c != 1 and group[c] == -1:
                if haveOne[c] and not (useOne):
                    selectedOne.append(c)
                    useOne = True
                group[c] = count
                qu += g[c]
        count += 1

if count > d or len(g[1]) < d:
    print("NO")
else:
    diffOne = list(set(g[1]) - set(selectedOne))
    diffOne = selectedOne + diffOne
    g[1] = diffOne[:d]
    visited = [False] * (1 + n)
    qVisit = [1]
    visited[1] = True

    print("YES")
    while qVisit:
        i = qVisit.pop()
        for j in g[i]:
            if not (visited[j]):
                print(i, j)
                visited[j] = True
                qVisit.append(j)
