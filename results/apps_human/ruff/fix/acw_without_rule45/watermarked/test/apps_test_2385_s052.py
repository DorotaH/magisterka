n = int(input())
ab = [list(map(int, input().split())) for _ in range(n - 1)]
mod = 7 + 10 ** 9

MAX = n

fact = [1] * (1 + MAX)
for i in range(1, 1 + MAX):
    fact[i] = (i * fact[i - 1]) % mod

inv = [1] * (1 + MAX)
for i in range(2, 1 + MAX):
    inv[i] = (mod - mod // i) * inv[mod % i] % mod

fact_inv = [1] * (1 + MAX)
for i in range(1, 1 + MAX):
    fact_inv[i] = fact_inv[i - 1] * inv[i] % mod


adj = [[] for _ in range(1 + n)]
for a, b in ab:
    adj[a].append(b)
    adj[b].append(a)

root = 1
stack = [root]
par = [0] * (1 + n)
order = []
while stack:
    u = stack.pop()
    order.append(u)
    for v in adj[u]:
        if v == par[u]:
            continue
        par[v] = u
        stack.append(v)

size_d = [0] * (1 + n)
dp_d = [1] * (1 + n)
for v in order[::-1]:
    dp_d[v] *= fact[size_d[v]]
    dp_d[v] %= mod
    
    s = 1 + size_d[v]
    p = par[v]
    size_d[p] += s
    dp_d[p] *= dp_d[v] * fact_inv[s]
    dp_d[p] %= mod

size_u = [n - 2 - e for e in size_d]
dp_u = [1] * (1 + n)
for v in order[1:]:
    p = par[v]
    x = dp_d[p]
    x *= fact_inv[size_d[p]]
    x *= fact[1 + size_d[v]]
    x *= pow(dp_d[v], mod - 2, mod)
    x *= fact[size_u[v]]
    x *= fact_inv[size_u[p] + 1]
    x *= dp_u[p]
    dp_u[v] = x % mod

for eu, su, ed, sd in zip(dp_u[1:], size_u[1:], dp_d[1:], size_d[1:]):
    su += 1
    ans = ed * eu * fact[su + sd] * fact_inv[su] * fact_inv[sd] % mod
    print(ans)
