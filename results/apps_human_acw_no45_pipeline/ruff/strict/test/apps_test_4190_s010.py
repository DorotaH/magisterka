n = int(input())
a = list(map(int, input().split()))
d = [0] * n
for v in map(int, input().split()):
    d[v] += 1
p = [0] + list(range(1, n))
r = []
for x in a:
    v = (n - x) % n
    while d[v] == 0:
        if d[p[v]] == 0:
            p[v] = p[p[v]]
        v = p[v]
    r += [(v + x) % n]
    d[v] -= 1
print(" ".join(map(str, r)))
