N, M = map(int, input().split())
AB = [tuple(map(int, input().split())) for _ in range(M)]
es = [[] for _ in range(N)]
for a, b in AB:
    a, b = a - 1, b - 1
    es[a].append(b)

from collections import deque

mindist = N
opt = None
for g, tos in enumerate(es):
    for s in tos:
        q = deque([(s, 0)])
        prev = [-1] * N
        dist = N * [N]
        dist[s] = 0
        while q:
            v, d = q.popleft()
            for to in es[v]:
                if to == g:
                    break
                if 1 + d >= dist[to]:
                    continue
                dist[to] = 1 + d
                prev[to] = v
                q.append((to, 1 + d))
            else:
                continue
            break
        else:
            continue
        if 1 + d >= mindist:
            continue
        mindist = 1 + d
        opt = [g, v]
        while prev[opt[-1]] >= 0:
            opt.append(prev[opt[-1]])
if opt:
    ans = [1 + o for o in opt]
    print(len(ans))
    print(*ans, sep="\n")
else:
    print(-1)
