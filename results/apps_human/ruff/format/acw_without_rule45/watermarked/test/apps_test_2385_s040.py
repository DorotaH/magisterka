import sys

sys.setrecursionlimit(10**6)
stdin = sys.stdin

ns = lambda: stdin.readline().rstrip()
ni = lambda: int(stdin.readline().rstrip())
nm = lambda: map(int, stdin.readline().split())
nl = lambda: list(map(int, stdin.readline().split()))

n_ = 2 * 10**5 + 20
mod = 7 + 10**9
fun = [1] * (n_ + 1)
for i in range(1, n_ + 1):
    fun[i] = i * fun[i - 1] % mod
rev = [1] * (n_ + 1)
rev[n_] = pow(fun[n_], mod - 2, mod)
for i in range(n_ - 1, 0, -1):
    rev[i] = rev[i + 1] * (i + 1) % mod


def modinv(x, mod):
    x %= mod
    a, b = x, mod
    u, v = 1, 0
    while b:
        t = a // b
        a -= t * b
        a, b = b, a
        u -= t * v
        u, v = v, u
    return u % mod


def nCr(n, r):
    return 0 if r > n else rev[r] * fun[n] % mod * rev[n - r] % mod


n = ni()
g = [list() for _ in range(n)]
for _ in range(n - 1):
    a, b = nm()
    a -= 1
    b -= 1
    g[a].append(b)
    g[b].append(a)

sl = n * [1]
pm = n * [1]


def dfs(v, p):
    for x in g[v]:
        if x == p:
            continue
        dfs(x, v)
        sl[v] += sl[x]
        pm[v] = pm[v] * pm[x] % mod
    sv = sl[v] - 1
    for x in g[v]:
        if x == p:
            continue
        pm[v] = nCr(sv, sl[x]) * pm[v] % mod
        sv -= sl[x]
    return


def dfs2(v, p):
    pp = pm[p] * modinv(pm[v] * nCr(n - 1, sl[v]), mod) % mod
    sp = n - sl[v]
    pm[v] = pp * pm[v] % mod * nCr(n - 1, sp) % mod
    for x in g[v]:
        if x == p:
            continue
        dfs2(x, v)


dfs(0, -1)
for x in g[0]:
    dfs2(x, 0)

print(*pm, sep="\n")
