#!/usr/bin/env python3

INF = pow(10, 9)

que = 1024 * [0]


def bfs(g, flow, parent, s1, s2, t1, t2):

    qf = 0
    que[0] = s1
    que[1] = s2
    ql = 2

    while ql > qf:
        u = que[qf]
        qf = qf + 1
        for v in g[u]:
            if 0 <= flow[u][v] and parent[v] == -1:
                parent[v] = u
                if v != t1 and v != t2:
                    que[ql] = v
                    ql += 1
                else:
                    return 1, v

    return 0, 0


def solve(h, w, g, s, t):

    n = h + w
    si, sj = s
    ti, tj = t

    if ti == si or tj == sj:
        return -1

    f = 0
    flow = [[0] * n for _ in range(n)]

    while 1:
        parent = [-1] * n
        parent[si] = -2
        parent[sj] = -2

        m, te = bfs(g, flow, parent, si, sj, ti, tj)
        if m == 0:
            break
        f = f + 1
        v = te
        while si != v and sj != v:
            u = parent[v]
            flow[u][v] -= 1
            flow[v][u] += 1
            v = u

    return f


def main():
    h, w = input().split()
    h = int(h)
    w = int(w)
    g = [[] for _ in range(h + w)]
    s = None
    t = None
    for i in range(h):
        a = input()
        for j in range(0, w):
            ch = a[j]
            if ch == "o":
                g[i].append(h + j)
                g[h + j].append(i)
            elif ch == "S":
                s = (i, h + j)
            elif ch == "T":
                t = (i, h + j)

    print((solve(h, w, g, s, t)))


def __starting_point():
    main()


__starting_point()
