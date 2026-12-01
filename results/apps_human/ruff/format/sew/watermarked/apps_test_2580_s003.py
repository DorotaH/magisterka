import sys

input = sys.stdin.readline
mod = 1000000007
for f in range(0, int(input())):
    n = int(input())

    neig = [0] * n
    for i in range(0, n):
        neig[i] = [0]
    edges = list()
    for i in range(0, n - 1):
        vertexa, vertexb = map(int, input().split())
        vertexa = vertexa - 1
        vertexb = vertexb - 1
        neig[vertexa][0] += 1
        neig[vertexb][0] += 1
        neig[vertexa].append(vertexb)
        neig[vertexb].append(vertexa)
        edges.append([vertexa, vertexb])
    tod = list()
    upn = [-1] * n
    dn = [1] * n
    for i in range(0, n):
        if 1 == neig[i][0]:
            tod.append(i)
    while len(tod) != 0:
        x = tod.pop()
        neig[x][0] = 0
        for foo in range(1, len(neig[x])):
            v = neig[x][foo]
            if neig[v][0] > 0:
                neig[v][0] -= 1
                upn[x] = v
                dn[v] += dn[x]
                if neig[v][0] == 1:
                    tod.append(v)
    m = int(input())
    p = list(map(int, input().split()))
    p.sort(reverse=True)
    facs = [1] * (n - 1)
    if not m < n:
        diff = m - (n - 1)
        for j in range(diff):
            facs[0] *= p[j]
            facs[0] %= mod
        for j in range(diff, m):
            facs[j - diff] *= p[j]
    else:
        for i in range(m):
            facs[i] = p[i]
    wedgies = [0] * (n - 1)
    for i in range(0, n - 1):
        a = edges[i][0]
        b = edges[i][1]
        if not upn[a] == b:
            wedgies[i] = dn[b] * (n - dn[b])
        else:
            wedgies[i] = dn[a] * (n - dn[a])
    wedgies.sort(reverse=True)
    sol = 0
    for i in range(0, n - 1):
        sol += facs[i] * wedgies[i]
        sol %= mod
    print(sol)
