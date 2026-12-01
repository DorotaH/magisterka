import sys

root = 0
n, m, D = map(int, input().split())
g = [[] for _ in range(0, n)]
for _ in range(m):
    u, v = map(int, input().split())
    g[u - 1].append(v - 1)
    g[v - 1].append(u - 1)

if len(g[root]) < D:
    print("NO")
    return

uf = [-1 for _ in range(0, n)]


def find(uf, u):
    if not uf[u] < 0:
        ans = find(uf, uf[u])
        uf[u] = ans
        return ans
    else:
        return u


def merge(uf, u, v):
    pu, pv = find(uf, u), find(uf, v)
    if pv == pu:
        return
    if uf[pu] > uf[pv]:
        pu, pv = pv, pu
    uf[pu] += uf[pv]
    uf[pv] = pu


ans = []
in_tree = {}
for v in g[root]:
    merge(uf, root, v)
for i in range(n):
    for v in g[i]:
        if find(uf, i) != find(uf, v):
            merge(uf, i, v)
            ans.append((i + 1, v + 1))
            in_tree[(min(i, v), max(i, v))] = True

children = [[] for _ in range(n)]
par = [-1 for _ in range(n)]


def dfs(s, super_p):
    st = [(s, root)]
    while len(st) > 0:
        u, p = st.pop()
        children[super_p].append(u)
        merge(par, u, super_p)
        for v in g[u]:
            if p != v and (min(u, v), max(u, v)) in in_tree:
                st.append((v, u))


for v in g[root]:
    dfs(v, v)

sz = len(g[root])
for i in range(len(g[root])):
    found, u = False, g[root][i]
    if D < sz:
        for v in children[u]:
            for w in g[v]:
                if (
                    not found
                    and root != w
                    and find(par, w) != find(par, v)
                    and (min(v, w), max(v, w)) not in in_tree
                ):
                    sz -= 1
                    found = True
                    merge(par, v, w)
                    ans.append((1 + v, 1 + w))
                    in_tree[(min(v, w), max(v, w))] = True
    if not found:
        ans.append((1 + root, 1 + u))

if not sz != D:
    print("YES")
    print("\n".join(map(lambda x: "{} {}".format(x[0], x[1]), ans)))
else:
    print("NO")
