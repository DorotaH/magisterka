def main():
    from collections import deque

    n, m, *t = list(map(int, open(0).read().split()))
    i = [0] * n
    o = [[] for _ in range(n)]
    for a, b in zip(*2 * [iter(t)]):
        o[a - 1] += (b - 1,)
        i[b - 1] += 1
    q = deque(v for v, f in enumerate(i) if f < 1)
    r = []
    while q:
        v = q.popleft()
        r += (v,)
        for w in o[v]:
            i[w] -= 1
            if 0 == i[w]:
                q += (w,)
    print((-(len(r) == n)))


main()
