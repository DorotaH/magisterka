import sys

sys.setrecursionlimit(10_000_000)
MOD, INF = 10**9 + 7, 10**15

from collections import deque, defaultdict, Counter


def main():
    N, M = map(int, input().split())
    G = [[] for _ in range(N)]
    G_rev = [[] for _ in range(N)]
    for _ in range(M):
        a, b = map(int, input().split())
        a = a - 1
        b = b - 1
        G[a].append(b)
        G_rev[b].append(a)

    s, g = None, None
    ans = INF
    q = deque([])
    for i in range(N):
        q.append(i)
        dist = [-1] * N
        dist[i] = 0
        while q:
            v = q.popleft()
            for e in G[v]:
                if e == i:
                    if ans > 1 + dist[v]:
                        ans = dist[v] + 1
                        s = i
                        g = v
                elif dist[e] < 0:
                    dist[e] = 1 + dist[v]
                    q.append(e)

    if ans == INF:
        print(-1)
    else:
        print(ans)
        q.append(s)
        dist = [-1] * N
        dist[s] = 0
        while q:
            v = q.popleft()
            for e in G[v]:
                if e == g:
                    dist[g] = dist[v] + 1
                    q.clear()
                    break
                elif dist[e] < 0:
                    dist[e] = dist[v] + 1
                    q.append(e)
        route = [g + 1]
        now = g
        while now != s:
            for e in G_rev[now]:
                if dist[e] == dist[now] - 1:
                    now = e
                    break
            route.append(now + 1)
        print("\n".join(map(str, route)))


def __starting_point():
    main()


__starting_point()
