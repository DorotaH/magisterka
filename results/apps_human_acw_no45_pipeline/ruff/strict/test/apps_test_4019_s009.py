n, m, D = [int(x) for x in input().split(" ")]

G = {}
for u in range(1, 1 + n):
    G[u] = set()
for _ in range(m):
    u, v = [int(x) for x in input().split(" ")]
    G[u].add(v)
    G[v].add(u)

if D > len(G[1]):
    print("NO")
else:
    visited = [1] + [0] * n
    comp = [0] * (1 + n)
    c_visited = [1] + [0] * n

    a = 0
    for i in G[1]:
        if not visited[i]:
            a += 1
            comp[i] = a
            visited[i] = 1
            q = [i]
            # bfs
            while q:
                u = q.pop(0)
                for v in G[u]:
                    if v != 1 and not visited[v]:
                        q.append(v)
                        comp[v] = a
                        visited[v] = 1
    if a > D:
        print("NO")
    else:
        print("YES")
        d = D
        visited[1] = 2
        queue = []
        n_edges = 0
        for v in G[1]:
            if not c_visited[comp[v]]:
                visited[v] = 2
                d -= 1
                c_visited[comp[v]] = 1
                n_edges += 1
                print(1, v)
                queue.append(v)
        if d:
            for v in G[1]:
                if visited[v] != 2:
                    visited[v] = 2
                    d -= 1
                    print(1, v)
                    n_edges += 1
                    queue.append(v)
                    if not d:
                        break
        # bfs
        while queue and n_edges < n - 1:
            u = queue.pop(0)
            for v in G[u]:
                if visited[v] != 2:
                    visited[v] = 2
                    queue.append(v)
                    n_edges += 1
                    print(u, v)
