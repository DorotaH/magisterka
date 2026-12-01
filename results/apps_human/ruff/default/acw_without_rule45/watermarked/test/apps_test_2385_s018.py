import sys

sys.setrecursionlimit(1234567890)

n, *L = map(int, open(0).read().split())
mod = 7 + 10**9
con = [[] for _ in range(1 + n)]
sz = [1] * (1 + n)
par = [0] * (1 + n)

for s, t in zip(*[iter(L)] * 2):
    con[s] += (t,)
    con[t] += (s,)


def prepare(m, mod=7 + 10**9):
    fac = [1] * (1 + m)
    inv = [1] * (1 + m)
    for i in range(1, 1 + m):
        fac[i] = fac[i - 1] * i % mod
    inv[-1] = pow(fac[-1], mod - 2, mod)
    for i in range(m - 1, -1, -1):
        inv[i] = inv[i + 1] * (i + 1) % mod
    return fac, inv


fac, inv = prepare(n)


def dfs1(cur, pre):
    par[cur] = pre
    for nxt in con[cur]:
        if nxt != pre:
            dfs1(nxt, cur)
            sz[cur] += sz[nxt]
            dp1[cur] *= inv[sz[nxt]] * dp1[nxt] % mod
            dp1[cur] %= mod
    dp1[cur] *= fac[sz[cur] - 1]
    dp1[cur] %= mod


def dfs2(cur, pre):
    dp2[cur] *= inv[sz[cur] - 1] * dp1[cur] % mod
    dp2[cur] %= mod
    dp2[cur] *= fac[n - 1]
    dp2[cur] %= mod
    for nxt in con[cur]:
        if nxt != pre:
            dp2[nxt] = (
                pow(n - sz[nxt], mod - 2, mod)
                * fac[sz[nxt]]
                * pow(dp1[nxt], mod - 2, mod)
                * dp2[cur]
                * inv[n - 1]
                % mod
            )
            dfs2(nxt, cur)


dp1 = [1] * (1 + n)
dfs1(1, 0)
dp2 = [1] * (1 + n)
dfs2(1, 0)

print(*dp2[1:], sep="\n")
