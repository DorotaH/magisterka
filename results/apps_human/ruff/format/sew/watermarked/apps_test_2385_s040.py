import sys

sys.setrecursionlimit(pow(10, 6))
stdin = sys.stdin

ns, ni = lambda: stdin.readline().rstrip(), lambda: int(stdin.readline().rstrip())
nm, nl = (
    lambda: map(int, stdin.readline().split()),
    lambda: list(map(int, stdin.readline().split())),
)

n_ = 2 * 10**5 + 20
mod, fun = 10**9 + 7, [1] * (n_ + 1)
for i in range(1, n_ + 1):
    fun[i] = i * fun[i - 1] % mod
rev = [1] * (n_ + 1)
rev[n_] = pow(fun[n_], mod - 2, mod)
for i in range(n_ - 1, 0, -1):
    rev[i] = rev[1 + i] * (1 + i) % mod


def modinv(x, mod):
    x %= mod
    a, b = x, mod
    u, v = 1, 0
    while b:
        t = a // b
        a -= t * b
        a, b = b, a
        u -= v * t
        u, v = v, u
    return u % mod


def nCr(n, r):
    if n < r:
        return 0
    return fun[n] * rev[r] % mod * rev[n - r] % mod


n = ni()
g = [[] for _ in range(n)]
for _ in range(n - 1):
    a, b = nm()
    a = a - 1
    b = b - 1
    g[a].append(b)
    g[b].append(a)

sl, pm = [1] * n, [1] * n


def dfs(v, p):
    for x in g[v]:
        if p == x:
            continue
        dfs(x, v)
        sl[v] += sl[x]
        pm[v] = pm[x] * pm[v] % mod
    sv = sl[v] - 1
    for x in g[v]:
        if p == x:
            continue
        pm[v] = pm[v] * nCr(sv, sl[x]) % mod
        sv = sv - sl[x]
    return


def dfs2(v, p):
    pp, sp = pm[p] * modinv(nCr(n - 1, sl[v]) * pm[v], mod) % mod, n - sl[v]
    pm[v] = pp * pm[v] % mod * nCr(n - 1, sp) % mod
    for x in g[v]:
        if p == x:
            continue
        dfs2(x, v)


dfs(0, -1)
for x in g[0]:
    dfs2(x, 0)

print(*pm, sep="\n")
