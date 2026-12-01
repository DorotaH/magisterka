import sys

sys.setrecursionlimit(pow(10, 6))

n, m = list(map(int, input().split()))
e = [[] for _ in range(n)]

for _ in range(0, m):
    a, b = list(map(int, input().split()))
    e[a - 1].append(b - 1)

c, ans = [0] * n, []


def search_path(p, temp):
    c[p] = 1
    for x in e[p]:
        if x in temp:
            print((-99999))
            return
        else:
            search_path(x, temp + [x])


t = 1
for i in range(0, n):
    if c[i] == 0:
        ans = search_path(i, [i])

print((-1))
