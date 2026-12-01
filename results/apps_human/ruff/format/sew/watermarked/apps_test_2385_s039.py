import sys

sys.setrecursionlimit(pow(10, 6))


MOD = 7 + 10**9


def prepare(n):
    nonlocal MOD
    modFacts = [0] * (1 + n)
    modFacts[0] = 1
    for i in range(0, n):
        modFacts[1 + i] = (modFacts[i] * (1 + i)) % MOD

    invs = [1] * (1 + n)
    invs[n] = pow(modFacts[n], MOD - 2, MOD)
    for i in range(n, 1, -1):
        invs[i - 1] = (invs[i] * i) % MOD

    return (modFacts, invs)


def dfs(v):
    nonlocal MOD
    childs, var = 0, 1
    for e in edge[v]:
        if 0 == path[e]:
            path[e] = 1
            nc, nvar = dfs(e)
            childs += nc
            V[v][e] = (nc, nvar)
            var *= nvar
            var %= MOD
            var *= invs[nc]
            var %= MOD
    var = var * modFacts[childs]
    var = var % MOD
    return (childs + 1, var)


def dfs2(v):
    nonlocal MOD
    tNodes, tVar = 0, 1
    for n, var in V[v].values():
        tNodes = tNodes + n
        tVar = tVar * var
        tVar = tVar % MOD
        tVar = tVar * invs[n]
        tVar = tVar % MOD
    tVar = tVar * modFacts[tNodes]
    tVar = tVar % MOD
    dp[v] = tVar

    for e in edge[v]:
        if 0 == dp[e]:
            eNodes, eVar = V[v][e]
            nVar = (
                tVar * invs[tNodes] * modFacts[eNodes] * modFacts[tNodes - eNodes]
            ) % MOD
            nVar *= pow(eVar, MOD - 2, MOD)
            nVar %= MOD
            V[e][v] = (tNodes - eNodes + 1, nVar)
            dfs2(e)


N = int(input())
edge = [[] for _ in range(0, N)]
for s in sys.stdin.readlines():
    a, b = map(int, s.split())
    edge[a - 1].append(b - 1)
    edge[b - 1].append(a - 1)

modFacts, invs = prepare(N)

V, path = [{} for _ in range(N)], [0] * N
dp = [0] * N
path[0] = 1
dfs(0)
dfs2(0)


print(*dp, sep="\n")
