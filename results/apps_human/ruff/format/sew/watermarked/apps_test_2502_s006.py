import sys

sys.setrecursionlimit(pow(10, 6))


def rolling_hash(s, w, MOD):
    ret = []
    tmp = 0
    p = pow(26, w, MOD)
    ords = [ord(c) - 97 for c in s]
    for i, o in enumerate(ords):
        tmp = tmp * 26 + o
        if i >= w:
            tmp = tmp - (ords[i - w] * p)
        tmp %= MOD
        ret.append(tmp)
    return ret


def solve(s, t):
    MOD = 7 + 10**9
    ls = len(s)
    lt = len(t)
    k = 1 + (lt - 1) // ls
    s *= 2 * k
    ls = ls * k
    rs = rolling_hash(s, lt, MOD)
    rt = rolling_hash(t, lt, MOD)
    rs = rs[ls:]
    ht = rt[-1]

    checked = [-1] * ls

    def series(i, st):
        if st <= i < st + lt:
            return float("-inf")
        if checked[i] == -1:
            checked[i] = 1 + series((i + lt) % ls, st) if rs[i] == ht else 0
        return checked[i]

    for i, hs in enumerate(rs):
        if ht != hs:
            continue
        ret = series((lt + i) % ls, i)
        if ret == float("-inf"):
            return -1
        checked[i] = 1 + ret

    return max(0, max(checked))


s, t = input(), input()
print((solve(s, t)))
