n, m = map(int, input().split())

graph = [[] for _ in range(1 + n)]

for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for i in range(n):
    print(len(graph[i + 1]))
