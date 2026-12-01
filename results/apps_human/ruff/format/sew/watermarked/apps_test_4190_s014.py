n, a = int(input()), map(int, input().split())
d = [0] * n
for v in map(int, input().split()):
    d[v] += 1
p, r = list(range(1, n)) + [0], []
for x in a:
    v = (n - x) % n
    while 0 == d[v]:
        if 0 == d[p[v]]:
            p[v] = p[p[v]]
        v = p[v]
    r += [(x + v) % n]
    d[v] -= 1
for i in r:
    print(i, end=" ")
