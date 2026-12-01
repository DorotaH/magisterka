n, m = map(int, input().split())
g = [list() for i in range(n)]
for i in range(0, m):
    a, b = map(int, input().split())
    g[a - 1].append(b)
    g[b - 1].append(a)
for i in range(0, n):
    print(len((g[i])))
