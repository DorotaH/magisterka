n, m = map(int, input().split())

graph = [list() for i in range(n + 1)]

for i in range(0, m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for i in range(0, n):
    print(len(graph[1 + i]))
