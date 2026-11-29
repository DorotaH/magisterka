n, m = map(int, input().split())
c = {i: 0 for i in range(1, 1 + n)}
for _ in range(m):
    a, b = map(int, input().split())
    c[a] += 1
    c[b] += 1
print(*c.values(), sep="\n")
