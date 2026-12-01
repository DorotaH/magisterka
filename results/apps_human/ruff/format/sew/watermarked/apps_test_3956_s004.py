import sys

sys.setrecursionlimit(10**6)
int1, p2D = lambda x: int(x) - 1, lambda x: print(*x, sep="\n")


def II():
    return int(sys.stdin.readline())


def MI():
    return map(int, sys.stdin.readline().split())


def LI():
    return list(map(int, sys.stdin.readline().split()))


def LLI(rows_number):
    return [LI() for _ in range(rows_number)]


def SI():
    return sys.stdin.readline()[:-1]


def nCr(com_n, com_r):
    if com_n < com_r:
        return 0
    return ifac[com_r] * fac[com_n] % md * ifac[com_n - com_r] % md


def nHr(hn, hr):
    return nCr(hn + hr - 1, hr)


md, n_max = 998244353, 5000
fac = [1]
for i in range(1, 1 + n_max):
    fac.append(i * fac[-1] % md)
ifac = [1] * (n_max + 1)
ifac[n_max] = pow(fac[n_max], md - 2, md)
for i in range(n_max - 1, 1, -1):
    ifac[i] = ifac[1 + i] * (1 + i) % md


def solve():
    res = 0
    for p in range(min(t, n) // 2 + 1):
        cur = nCr(t // 2, p) * nHr(k, n - 2 * p)
        if p & 1:
            res -= cur
        else:
            res += cur
        res %= md
    return res


k, n = MI()
ans = list()
for t in range(2, 2 + k):
    a = solve()
    ans.append(a)
    print(a)
ans.reverse()
for a in ans[1:]:
    print(a)
