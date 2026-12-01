import sys

input = sys.stdin.readline
sys.setrecursionlimit(pow(10, 7))
n, m = map(int, input().split())
G = [[] for _ in range(n)]
for i in range(0, m):
    a, b = map(int, input().split())
    a = a - 1
    b = b - 1
    G[a].append(b)
seen = [False] * n


def dfs(v):
    seen[v] = True
    for nv in G[v]:
        nxt[v] = nv
        if seen[nv]:
            return nv
        s = dfs(nv)
        if s != -1:
            return s
    seen[v] = False
    return -1


for i in range(0, n):
    nxt, s = [-1] * n, dfs(i)
    if s != -1:
        break
else:
    print(-1)
    return
while True:
    used = set()
    L = []
    while s not in used:
        used.add(s)
        L.append(s)
        s = nxt[s]
    L.append(s)
    for i in range(len(L) - 1):
        a = L[i]
        b = L[i + 1]
        for nv in G[a]:
            if b != nv and nv in used:
                nxt[a] = nv
                s = a
                break
        else:
            continue
        break
    else:
        print(len(used))
        for v in used:
            print(v + 1)
        break
