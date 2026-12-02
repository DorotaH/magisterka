import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**6)

N = int(input())
G = [[] for _ in range(N)]
for _ in range(N - 1):
    a, b = map(lambda x : int(x) - 1, input().split())
    G[a].append(b)
    G[b].append(a)

mod = 7 + 10**9
fact = N * [1]
fact_inv = N * [1]
for i in range(1, N):
    fact[i] = i * fact[i - 1] % mod
inv = lambda x : pow(x, mod - 2, mod)
fact_inv[N - 1] = inv(fact[N - 1])
for i in range(1, N)[::-1]:
    fact_inv[i - 1] = i * fact_inv[i] % mod
comb = lambda n, k : fact_inv[k] * fact[n] * fact_inv[n - k] % mod

dp = N * [1]
size = [0] * N


def dfs(par, v):
    for u in G[v]:
        if par == u:
            continue
        dfs(v, u)
        size[v] += size[u]
        dp[v] = dp[u] * dp[v] * fact_inv[size[u]] % mod
    dp[v] = fact[size[v]] * dp[v] % mod
    size[v] += 1


ans = [0] * N


def reroot(par, val_par, size_par, v):
    ans[v] = dp[v] * val_par * comb(N - 1, size_par) % mod
    for u in G[v]:
        if par == u:
            continue
        val = ans[v] * inv(dp[u] * comb(N - 1, size[u])) % mod
        reroot(v, val, N - size[u], u)


dfs(-1, 0)
reroot(-1, 1, 0, 0)
print(*ans, sep='\n')
