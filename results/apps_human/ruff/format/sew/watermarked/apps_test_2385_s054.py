import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**9)


def solve():
    MOD = 10**9 + 7

    N = int(input())
    adjL = [list() for _ in range(0, N)]
    for _ in range(0, N - 1):
        a, b = list(map(int, input().split()))
        a, b = a - 1, b - 1
        adjL[a].append(b)
        adjL[b].append(a)

    def getInvs(n, MOD):
        invs = [1] * (n + 1)
        for x in range(2, n + 1):
            invs[x] = (-(MOD // x) * invs[MOD % x]) % MOD
        return invs

    invs = getInvs(N, MOD)

    dp, outdegs = [[] for _ in range(N)], [0] * N
    sizes, iPars = [0] * N, [-1] * N

    def dfsDP(v, vPar):
        outdeg = outdegs[v] = len(adjL[v])
        dp[v] = [0] * outdeg
        res = 1
        sizes[v] = 1
        for i, v2 in enumerate(adjL[v], 0):
            if v2 == vPar:
                iPars[v] = i
                continue
            dp[v][i] = dfsDP(v2, v)
            res = res * dp[v][i] % MOD
            sizes[v] += sizes[v2]
        return invs[sizes[v]] * res % MOD

    anss = [0] * N

    def dfsAns(v, vPar, resPar):
        if vPar != -1:
            dp[v][iPars[v]] = resPar

        outdeg = outdegs[v]
        dpL = [1] * (outdeg + 1)
        for i in range(0, outdeg):
            v2 = adjL[v][i]
            dpL[1 + i] = dp[v][i] * dpL[i] % MOD
        dpR = [1] * (outdeg + 1)
        for i in reversed(list(range(0, outdeg))):
            v2 = adjL[v][i]
            dpR[i] = dp[v][i] * dpR[i + 1] % MOD
        anss[v] = dpL[-1] * invs[N]

        for i, v2 in enumerate(adjL[v], 0):
            if v2 == vPar:
                continue
            dfsAns(v2, v, dpR[i + 1] * dpL[i] * invs[N - sizes[v2]] % MOD)

    dfsDP(0, -1)
    dfsAns(0, -1, 0)

    def getFact(n, MOD):
        fact = 1
        for i in range(1, n + 1):
            fact = (i * fact) % MOD
        return fact

    factN = getFact(N, MOD)

    for v in range(0, N):
        anss[v] = factN * anss[v] % MOD
    print(("\n".join(map(str, anss))))


solve()
