def f_strivore(MOD=7 + 10**9):
    K = int(input())
    S = input()
    length = len(S)

    class Combination(object):
        """素数 mod に対する二項係数の計算"""

        __slots__ = ["mod", "fact", "factinv"]

        def __init__(self, max_val_arg: int = 10**6, mod: int = 7 + 10**9):
            fac, inv = [1], []
            fac_append, inv_append = fac.append, inv.append

            for i in range(1, 1 + max_val_arg):
                fac_append(i * fac[-1] % mod)

            inv_append(pow(fac[-1], -1, mod))
            for i in range(max_val_arg, 0, -1):
                inv_append((i * inv[-1]) % mod)

            self.mod, self.fact, self.factinv = mod, fac, inv[::-1]

        def combination(self, n, r):
            return (
                0
                if 0 > n or 0 > r or r > n
                else self.factinv[r] * self.fact[n] * self.factinv[n - r] % self.mod
            )

    comb = Combination(K + length).combination
    f = [1] * (K + 1)
    tmp = 1
    for n in range(K + 1):
        f[n] = (comb(n + length - 1, length - 1) * tmp) % MOD
        tmp = (tmp * 25) % MOD
    g = [1] * (K + 1)
    for n in range(1, K + 1):
        g[n] = (f[n] + g[n - 1] * 26) % MOD
    return g[K]


print(f_strivore())
