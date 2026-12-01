n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

c = [list() for _ in range(n + 1)]

for a, b in edges:
    c[a].append(b)
    c[b].append(a)

for i in range(1, 1 + n):
    print(len(c[i]))
