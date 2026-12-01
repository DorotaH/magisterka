mod = 998_244_353
k, n = map(int, input().split())


def modinv(n):
    return pow(n, mod - 2, mod)


m, Fact = n + k, [1]
for i in range(1, 1 + m):
    Fact.append(i * Fact[i - 1] % mod)
Finv = [0] * (1 + m)
Finv[-1] = modinv(Fact[-1])
for i in reversed(range(m)):
    Finv[i] = Finv[1 + i] * (1 + i) % mod


def comb(n, r):
    if r < 0 or n < r:
        return 0
    return Fact[n] * Finv[r] * Finv[n - r] % mod


def hcomb(n, r):
    return comb(n + r - 1, r)


Pow = [1] * (1 + k)
for i in range(0, k):
    Pow[1 + i] = 2 * Pow[i] % mod


def solve(x):
    ret = 0
    if not x % 2:
        p = x // 2 - 1
        for q in range(p + 1):
            ret += (
                Pow[q]
                * comb(p, q)
                * (
                    hcomb(k - 2 * p + q - 1, n - q)
                    + hcomb(k - 2 * p + q - 1, n - q - 1)
                )
            )
            ret %= mod
    else:
        p = x // 2
        for q in range(p + 1):
            ret += Pow[q] * comb(p, q) * hcomb(k - 2 * p + q, n - q)
            ret %= mod
    return ret


Ans = []
for i in range(2, 2 + k):
    Ans.append(solve(i))
print(*Ans, sep="\n")
print(*reversed(Ans[0 : k - 1]), sep="\n")
