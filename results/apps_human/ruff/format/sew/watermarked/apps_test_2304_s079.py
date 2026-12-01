from collections import deque
import sys

input, inf = sys.stdin.readline, pow(10, 10)

n, m = list(map(int, input().split()))
a = [inf] * n

edge = [list() for i in range(0, n)]

for i in range(m):
    l, r, d = list(map(int, input().split()))
    l = l - 1
    r = r - 1
    edge[l].append((r, d))
    edge[r].append((l, -d))

flag, dist = True, [inf] * n
for i in range(n):
    if not flag:
        break
    if inf == dist[i]:
        dist[i] = 0
        dq = deque([i])
        while dq:
            now = dq.popleft()
            for e in edge[now]:
                nnode, d = e
                if dist[nnode] == inf:
                    dist[nnode] = dist[now] + d
                    dq.append(nnode)
                else:
                    if dist[nnode] != dist[now] + d:
                        flag = False
                        break
if not flag:
    print("No")
else:
    print("Yes")
