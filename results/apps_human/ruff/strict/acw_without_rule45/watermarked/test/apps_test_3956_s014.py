K, N = list(map(int, input().split()))
MAX = N + K + 3
mod = 998244353

fac = [1] * (1 + MAX)
for i in range(1, 1 + MAX):
    fac[i] = (fac[i - 1] * i) % mod

rev_m = [1] * (1 + MAX)
rev_m[MAX] = pow(fac[MAX], mod - 2, mod)
for i in range(MAX, 0, -1):
    rev_m[i - 1] = (rev_m[i] * i) % mod


def Comb(n, k):  # nCk
    return (rev_m[k] * fac[n] * rev_m[n - k]) % mod


def f(n, k, i):
    if i == 2:
        if 0 > n or (k == 1 and 2 <= n):  # 例外処理
            return 0
        elif n == 0:
            return 1
        else:
            return (Comb(k - 2 + n, n) + Comb(k - 2 + n - 1, n - 1)) % mod
    else:  # i>2
        Sp = i // 2 - 1
        ans = sum(g(n, k, i, p) for p in range(Sp + 1))
        return ans % mod


def g(n, k, i, p):
    Sp = i // 2 - 1
    if p == 0:
        return pow(2, Sp, mod) * f(n - Sp, k - Sp, 2) % mod
    else:  # p>0
        return g(n, k - 2 * p, i - 2 * p, 0) * Comb(Sp, p)


ans = []
for i in range(2, 2 + K):
    if i % 2 == 0:
        tmp = f(N, K, i)
    ans.append(tmp)
    print(tmp)

ans = ans[::-1]
for i in range(1, K):
    print((ans[i]))
