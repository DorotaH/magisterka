from sys import stdin
from collections import deque


def main():
    # 入力
    readline = stdin.readline
    n, m = map(int, readline().split())
    G = [[] for _ in range(1 + n)]
    for _ in range(m):
        l, r, d = map(int, readline().split())
        G[l].append((r, d))
        G[r].append((l, -d))

    flags = [False] * (1 + n)
    flags[0] = True
    inf = 10**10
    x = [-inf] * (1 + n)
    q = deque([])
    ans = True
    for i in range(1, 1 + n):
        if ans == False:
            break
        if flags[i] == False:
            x[i] = 0
            flags[i] = True
            q.append(i)
            while 0 < len(q):
                now = q.popleft()
                for t in G[now]:
                    nex = t[0]
                    cost = t[1]
                    if x[nex] == -inf:
                        x[nex] = x[now] + cost
                    else:
                        if x[nex] != x[now] + cost:
                            ans = False
                            break
                    if flags[nex] == False:
                        flags[nex] = True
                        q.append(nex)

    print("Yes" if ans else "No")


def __starting_point():
    main()


__starting_point()
