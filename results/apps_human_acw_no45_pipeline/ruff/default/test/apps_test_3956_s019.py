mod = 998244353
k, n = map(int, input().split())


def modinv(n):
    return pow(n, mod - 2, mod)


m = k + n
Fact = [1]
Fact.extend(i * Fact[i - 1] % mod for i in range(1, 1 + m))
Finv = [0] * (1 + m)
Finv[-1] = modinv(Fact[-1])
for i in range(m - 1, -1, -1):
    Finv[i] = Finv[i + 1] * (i + 1) % mod


def comb(n, r):
    return 0 if 0 > r or r > n else Fact[n] * Finv[r] * Finv[n - r] % mod


def hcomb(n, r):
    return comb(r + n - 1, r)


Pow = [1] * (k + 1)
for i in range(k):
    Pow[i + 1] = 2 * Pow[i] % mod


def solve(x):
    ret = 0
    if x % 2:
        p = x // 2
        for q in range(1 + p):
            ret += Pow[q] * comb(p, q) * hcomb(k - 2 * p + q, n - q)
            ret %= mod
    else:
        p = x // 2 - 1
        for q in range(1 + p):
            ret += (
                Pow[q]
                * comb(p, q)
                * (
                    hcomb(k - 2 * p + q - 1, n - q)
                    + hcomb(k - 2 * p + q - 1, n - q - 1)
                )
            )
            ret %= mod
    return ret


Ans = [solve(i) for i in range(2, 2 + k)]
print(*Ans, sep="\n")
print(*reversed(Ans[: k - 1]), sep="\n")
