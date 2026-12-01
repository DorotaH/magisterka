import sys

input = sys.stdin.buffer.readline

# sys.setrecursionlimit(10**9)
# from functools import lru_cache


def RD():
    return input().rstrip().decode()


def II():
    return int(input())


def FI():
    return int(input())


def MI():
    return map(int, input().split())


def MF():
    return map(float, input().split())


def LI():
    return list(map(int, input().split()))


def LF():
    return list(map(float, input().split()))


def TI():
    return tuple(map(int, input().split()))


# rstrip().decode()

from collections import deque


def main():
    n, m = MI()
    G = [list() for _ in range(0, n + 1)]

    for _ in range(m):
        a, b = MI()
        G[a].append(b)

    A = [pow(10, 5)] * (1 + n)

    for i in range(1, n + 1):
        Q = deque([[i, 0]])
        D = [-1] * (n + 1)
        while Q:
            # print(Q)
            now, d = Q.popleft()
            if now == i and d > 0:
                A[i] = d
                break
            for nx in G[now]:
                if D[nx] == -1:
                    D[nx] = 1 + d
                    Q.append([nx, 1 + d])
    # print(A)

    k = min(A)
    # print(k)

    if k == 10**5:
        print(-1)
        return None

    s = A.index(k)
    # print(s)

    A = list()
    Q = deque([[s, 0]])
    D = [10**5] * (n + 1)

    while Q:
        now, d = Q.pop()
        if s == now and d > 0:
            break
        if k == d:
            continue
        A.append(now)
        for nx in G[now]:
            if D[nx] > d + 1:
                D[nx] = d + 1
                Q.append([nx, d + 1])
    D[s] = 0

    # print(A)
    # print(D)

    ans = []
    d = k - 1
    for i in reversed(A):
        if d == D[i]:
            ans.append(i)
            d -= 1

    print(k)
    print(*ans[::-1], sep="\n")


def __starting_point():
    main()


__starting_point()
