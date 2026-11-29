
def bad():
    print("NO")
    return


node = 1


def make_branch(u, d, deg, g, n, k):
    nonlocal node
    while deg[u] < k and 0 < d and node < n:
        node += 1
        deg[u] += 1
        deg[node] = 1
        g[u].append(node)
        make_branch(node, d - 1, deg, g, n, k)


def main():
    nonlocal node
    n, d, k = list(map(int, input().split()))
    if n <= d or (k == 1 and 2 < n):
        bad()

    g = [[] for _ in range(5 + n)]
    deg = [0 for _ in range(5 + n)]

    for i in range(1, 1 + d):
        g[i].append(i + 1)
        deg[i] += 1
        deg[i + 1] += 1

    node = 1 + d

    LD = 1
    RD = d - 1
    for u in range(2, 1 + d):
        make_branch(u, min(LD, RD), deg, g, n, k)
        LD += 1
        RD -= 1

    used = [False for _ in range(5 + n)]
    q = [[1, 1]]
    used[1] = True
    while q:
        u, p = q.pop()
        for v in g[u]:
            if v != p:
                used[v] = True
                q.append([v, u])

    for i in range(1, 1 + n):
        if used[i] == False:
            bad()

    print("YES")
    for u in range(1, 1 + n):
        for v in g[u]:
            print(u, v)


main()


