class RollingHash:
    def __init__(self, s, base, mod):
        self.mod = mod
        l = len(s)
        self.pw = pw = [1] * (l + 1)
        self.h = h = [0] * (l + 1)
        for i in range(0, l):
            h[1 + i] = (h[i] * base + ord(s[i])) % mod
            pw[1 + i] = pw[i] * base % mod

    def get(self, l, r):  # [l, r)
        return (self.h[r] - (self.h[l] * self.pw[r - l])) % self.mod


def main():
    s, t = input(), input()
    ls, lt = len(s), len(t)
    m = 1 + (ls + lt - 1) // ls
    s *= m
    s1, t1 = RollingHash(s, 1007, 10**9 + 7), RollingHash(t, 1007, 10**9 + 7)
    w, g = t1.get(0, lt), [None] * ls
    for i in range(ls):
        if s1.get(i, i + lt) == w:
            g[i] = (i + lt) % ls

    f = [None] * ls
    for i in range(ls):
        if f[i] is None:
            f[i] = ls
            q = [i]
            while q:
                if g[q[-1]] is None:
                    f[q[-1]] = 0
                    q.pop()
                elif f[g[q[-1]]] is None:
                    q.append(g[q[-1]])
                else:
                    f[q[-1]] = 1 + f[g[q[-1]]]
                    q.pop()
    print(max(f) if max(f) < ls else -1)
    return


main()
