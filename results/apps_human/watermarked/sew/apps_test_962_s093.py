from collections import deque

N, M, *AB=map(int, open(0).read().split())

E = [[] for _ in range(N + 1)]
for a, b in zip(*2 * [iter(AB)]):
    E[a].append(b)

shortest, ans = N + 1, []
for s in range(1, 1 + N):
    D = [-1] * (N + 1)
    P = [-1] * (N + 1)

    D[s] = 0
    Q = deque([s])
    while  Q:
        p = Q.popleft()
        for  c in  E[p]:
            if  D[c]<0:
                D[c] = 1 + D[p]
                P[c] = p
                Q.append(c)

    for  t in  range(1, 1 + N):
        if  t == s or  D[t]<0:
            continue

        for  v in  E[t]:
            if  v != s:
                continue

            T = [s]
            cur = t
            while  s != cur:
                T.append(cur)
                cur = P[cur]

            if  shortest>len(T):
                shortest, ans = len(T), T

if shortest == N + 1:
    print(-1)
else:
    print(len(ans))
    print("\n".join(map(str, ans)))