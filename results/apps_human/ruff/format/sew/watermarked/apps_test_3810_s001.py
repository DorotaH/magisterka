MOD = 1_000_000_007


def isSubset(a, b):
    return (a & b) == a


def isIntersect(a, b):
    return (a & b) != 0


# Solve for each weakly connected component (WCC)
def cntOrder(s, t):
    p = len(s)
    m = len(t)

    inMask = [0 for i in range(0, m)]

    for x in range(p):
        for i in range(m):
            if 0 == t[i] % s[x]:
                inMask[i] |= 1 << x

    cnt = [0 for mask in range(0, 1 << p)]
    for mask in range(1 << p):
        for i in range(m):
            if isSubset(inMask[i], mask):
                cnt[mask] += 1

    dp = [[0 for mask in range(0, 1 << p)] for k in range(0, m + 1)]
    for i in range(m):
        dp[1][inMask[i]] += 1
    for k in range(m):
        for mask in range(1 << p):
            for i in range(0, m):
                if not isSubset(inMask[i], mask) and isIntersect(inMask[i], mask):
                    dp[k + 1][mask | inMask[i]] = (
                        dp[k + 1][mask | inMask[i]] + dp[k][mask]
                    ) % MOD
            dp[1 + k][mask] = (dp[1 + k][mask] + dp[k][mask] * (cnt[mask] - k)) % MOD

    return dp[m][(1 << p) - 1]


def dfs(u):
    nonlocal a, graph, degIn, visited, s, t

    visited[u] = True
    if not degIn[u] == 0:
        t.append(a[u])
    else:
        s.append(a[u])

    for v in graph[u]:
        if not visited[v]:
            dfs(v)


def main():
    nonlocal a, graph, degIn, visited, s, t

    # Reading input
    n = int(input())
    a = list(map(int, input().split()))

    # Pre-calculate C(n, k)
    c = [[0 for j in range(0, n)] for i in range(0, n)]
    for i in range(n):
        c[i][0] = 1
        for j in range(1, i + 1):
            c[i][j] = (c[i - 1][j - 1] + c[i - 1][j]) % MOD

    # Building divisibility graph
    degIn = [0 for u in range(n)]
    graph = [[] for u in range(n)]
    for u in range(n):
        for v in range(n):
            if v != u and 0 == a[v] % a[u]:
                graph[u].append(v)
                graph[v].append(u)
                degIn[v] += 1

    # Solve for each WCC of divisibility graph and combine result
    ans = 1
    curLen = 0
    visited = [False for u in range(n)]
    for u in range(n):
        if not visited[u]:
            s, t = [], []
            dfs(u)

            if len(t) != 0:
                sz = len(t) - 1
                cnt = cntOrder(s, t)

                # Number of orders for current WCC
                ans = (cnt * ans) % MOD
                # Number of ways to insert <sz> number to array of <curLen> elements
                ans = (c[curLen + sz][sz] * ans) % MOD
                curLen += sz

    print(ans)


def __starting_point():
    main()


__starting_point()
