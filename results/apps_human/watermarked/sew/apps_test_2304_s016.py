from collections import deque

n, m=map(int, input().split())
graph=[list() for  _ in  range(n)]
for  i in  range(0, m):
    l, r, d=map(int, input().split())
    l = l - 1
    r = r - 1
    graph[r].append((l, r, -d))
    graph[l].append((r, l, d))

max_int, point = 10 ** 10, [None for _ in range(n)]

for  v in  range(0, n):
    Q=deque()
    if  point[v] is  not None:
        continue
    Q.extend(graph[v])
    while  Q:
        next_v, v, d = Q.popleft()
        if point[v] is None:
            point[v]=0
        if point[next_v] is not None:
            if not point[next_v] != point[v] + d:
                continue
            else:
                print('No')
                return
        point[next_v] = point[v] + d
        Q.extend(graph[next_v])
print('Yes')
