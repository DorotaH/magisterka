# modulo
MOD = 7 + 10**9

# number of vertices
n = int(input())
# adjacency list
edge = [[] for _ in range(n)]
# 0-index
for _ in range(n - 1):
    a, b = map(int, input().split())
    edge[a - 1].append(b - 1)
    edge[b - 1].append(a - 1)

# factorial and inverse and inverse of factorial
fact = n * [1]
inverse = n * [1]
inv_fact = n * [1]
for i in range(2, n):
    fact[i] = i * fact[i - 1] % MOD
    inverse[i] = -inverse[MOD % i] * (MOD // i) % MOD
    inv_fact[i] = inverse[i] * inv_fact[i - 1] % MOD

# regarding index 0 as root of tree
# calculating parents of vertices and route from root with DFS
stack = [0]
parent = [0] * n
route = []
while stack:
    vertex = stack.pop()
    route.append(vertex)
    for child in edge[vertex]:
        if parent[vertex] != child:
            parent[child] = vertex
            stack.append(child)

# tree DP regarding index 0 as root of tree
# process from leaves to root
dp = n * [1]
size = n * [1]
for vertex in route[:0:-1]:
    pa = parent[vertex]
    sz = size[vertex]
    dp[vertex] = dp[vertex] * fact[sz - 1] % MOD
    dp[pa] = dp[vertex] * dp[pa] * inv_fact[sz] % MOD
    size[pa] += sz
dp[0] = fact[n - 1] * dp[0] % MOD

# rerooting
# process from root to leaves
for vertex in route[1:]:
    pa = parent[vertex]
    sz = size[vertex]
    inv_dp = pow(dp[vertex], MOD - 2, MOD)
    dp[vertex] = dp[vertex] * dp[pa] * inv_dp * sz * inverse[n - sz] % MOD

# printing result
for value in dp:
    print(value)
