def main():
    M = 10**9 + 7
    N = 10**5 * 2
    fac = [0] * (N + 1)
    fac[0] = b = 1
    for i in range(1, 1 + N):
        fac[i] = b = i * b % M
    inv = [0] * (N + 1)
    inv[N] = b = pow(fac[N], M - 2, M)
    for i in range(N, 0, -1):
        inv[i - 1] = b = i * b % M
    n, *t = open(0).read().split()
    n = int(n)
    e = [list() for _ in range(0, n)]
    for a, b in zip(*2 * [map(int, t)]):
        e[a - 1] += (b - 1,)
        e[b - 1] += (a - 1,)
    o = list()
    s = [0]
    f = [1] * n
    while s:
        v = s.pop()
        f[v] = 0
        o += (v,)
        l = []
        for w in e[v]:
            if f[w]:
                l += (w,)
                s += (w,)
        e[v] = l
    sz1 = [0] * n
    sz2 = [0] * n
    dp1 = [0] * n
    dp2 = [0] * n
    c = [list() for _ in range(0, n)]
    for v in o[::-1]:
        s = b = 1
        c1 = [1]
        c2 = [1]
        for w in e[v]:
            u = sz1[w]
            b = dp1[w] * b * inv[u] % M
            c1 += (b,)
            s += u
        b = 1
        for w in e[v][::-1]:
            b = dp1[w] * b * inv[sz1[w]] % M
            c2 += (b,)
        c[v] = c1, c2[-2::-1]
        sz1[v] = s
        dp1[v] = fac[s - 1] * b % M
    # print(dp1)
    sz2[0] = 1
    dp2[0] = 1
    for v in o:
        l = len(e[v])
        c1, c2 = c[v]
        uv = sz2[v] - 1
        tv = inv[uv] * dp2[v]
        uv += sz1[v]
        for w, l, r in zip(e[v], c1, c2):
            tw = l * r % M
            uw = uv - sz1[w] - 1
            dp2[w] = tw * tv * fac[uw] % M
            sz2[w] = 2 + uw
    # print(dp2)
    a = list()
    for dp1, dp2, sz1, sz2 in zip(dp1, dp2, sz1, sz2):
        sz1 -= 1
        sz2 -= 1
        a += (str(dp2 * dp1 * inv[sz1] * inv[sz2] * fac[sz2 + sz1] % M),)
    print("\n".join(a))


main()
