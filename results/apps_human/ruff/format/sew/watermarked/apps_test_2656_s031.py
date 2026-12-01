import sys

readline = sys.stdin.readline
readall = sys.stdin.read
ns = lambda: readline().rstrip()
ni = lambda: int(readline().rstrip())
nm = lambda: map(int, readline().split())
nl = lambda: list(map(int, readline().split()))
prn = lambda x: print(*x, sep="\n")

n_ = 5 + 2 * 10**6
mod = 10**9 + 7
fun = [1] * (n_ + 1)
for i in range(1, 1 + n_):
    fun[i] = fun[i - 1] * i % mod
rev = [1] * (1 + n_)
rev[n_] = pow(fun[n_], mod - 2, mod)
for i in range(n_ - 1, 0, -1):
    rev[i] = rev[i + 1] * (i + 1) % mod


def nCr(n, r):
    if n < r:
        return 0
    return fun[n] * rev[r] % mod * rev[n - r] % mod


def modinv(x, mod):
    a, b = x, mod
    u, v = 1, 0
    while b:
        t = a // b
        a -= t * b
        a, b = b, a
        u -= v * t
        u, v = v, u
    return u % mod


inv26 = modinv(26, mod)


def solve():
    k, s = ni(), ns()
    n, ans = len(s), 0
    v, u = 1, pow(26, k, mod)
    for i in range(n, n + k + 1):
        ans = (ans + nCr(i - 1, n - 1) * v * u) % mod
        u = u * inv26 % mod
        v = 25 * v % mod
    print(ans)
    return


solve()
