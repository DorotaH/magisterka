n = int(input())
arr = [list(map(int, input().split())) for _ in range(n - 1)]
graph = [list() for _ in range(n)]
for a, b in arr:
    graph[a - 1].append(b - 1)
    graph[b - 1].append(a - 1)


mod, fac = 10**9 + 7, [1] * (n + 1)
inv, ifac = [1] * (n + 1), [1] * (n + 1)
for i in range(2, 1 + n):
    fac[i] = fac[i - 1] * i % mod
    inv[i] = (-(mod // i) * inv[(mod % i)]) % mod
    ifac[i] = ifac[i - 1] * inv[i] % mod

parents, children = [-1] * n, [[] for _ in range(n)]
orders = list()
stack, flags = [0], [True] * n
flags[0] = False
while stack:
    tmp = stack.pop()
    orders.append(tmp)
    for node in graph[tmp]:
        if flags[node]:
            flags[node] = False
            children[tmp].append(node)
            stack.append(node)
            parents[node] = tmp

size, dp = [1] * (n + 1), [1] * (n + 1)
for child in orders[::-1]:
    parent = parents[child]
    size[parent] += size[child]
    dp[child] = dp[child] * fac[size[child] - 1] % mod
    dp[parent] = dp[child] * dp[parent] * ifac[size[child]] % mod
_ = size.pop()
_ = dp.pop()

size2, dp2 = [n - i + 1 for i in size], [1] * n
dp2[0] = dp[0]
for parent in orders[1:]:
    child = parents[parent]
    dp2[parent] = dp2[parent] * size[parent] * dp2[child] * inv[size2[parent] - 1] % mod

for i in range(0, n):
    print(dp2[i])
