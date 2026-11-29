def dfs(v, t, f, used, graph):
    if v == t:
        return f
    used[v] = True
    for to in graph[v]:
        c = graph[v][to]
        if used[to] or c == 0:
            continue
        d = dfs(to, t, min(f, c), used, graph)
        if 0 < d:
            graph[v][to] -= d
            graph[to][v] += d
            return d
    return 0
 

def max_flow(s, t, graph):
    flow = 0
    while True:
        used = [False] * len(graph)
        f = dfs(s, t, float('inf'), used, graph)
        flow += f
        if f in [0, float('inf')]:
            return flow
 

H, W = map(int, input().split())

a = [input() for _ in range(H)]
a = [list(a[i]) for i in range(H)]

graph = [{} for _ in range(W + H + 2)]

for h in range(H):
    for w in range(W):
        if a[h][w] == 'o':
            graph[h][w + H] = 1
            graph[w + H][h] = 1
        if a[h][w] == 'S':
            graph[W + H][h] = float('inf')
            graph[W + H][w + H] = float('inf')
            graph[h][W + H] = 0
            graph[w + H][W + H] = 0
        if a[h][w] == 'T':
            graph[W + H + 1][h] = 0
            graph[W + H + 1][w + H] = 0
            graph[h][W + H + 1] = float('inf')
            graph[w + H][W + H + 1] = float('inf')

ans = max_flow(W + H, W + H + 1, graph)
if ans == float('inf'):
    ans = -1

print(ans)
