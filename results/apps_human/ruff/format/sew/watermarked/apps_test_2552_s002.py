from sys import stdin
import sys

sys.setrecursionlimit(300_000)


def dfs(v, pa):

    good = 0
    bad = 0
    for nex in lis[v]:
        if nex != pa:
            nans, ng, nb = dfs(nex, v)
            if not nans:
                return (nans, 0, 0)
            good = good + ng
            bad = bad + nb

    num = bad + good + p[v]
    if not (num - h[v]) % 2 == 0:
        return False, 0, 0
    else:
        newbad = (num - h[v]) // 2
    newgood = num - newbad

    if not (newbad - p[v] > bad or newgood < good or newbad < 0 or newgood < 0):
        return True, newgood, newbad
    else:
        return False, 0, 0


tt = int(stdin.readline())

for loop in range(tt):
    n, m = list(map(int, stdin.readline().split()))
    p, h = (
        list(map(int, stdin.readline().split())),
        list(map(int, stdin.readline().split())),
    )

    lis = [[] for i in range(n)]
    for i in range(0, n - 1):
        v, u = list(map(int, stdin.readline().split()))
        v = v - 1
        u = u - 1
        lis[v].append(u)
        lis[u].append(v)

    ans, good, bad = dfs(0, 0)

    if ans:
        print("YES")
    else:
        print("NO")
