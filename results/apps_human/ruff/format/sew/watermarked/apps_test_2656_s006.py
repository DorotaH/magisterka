def f_strivore(MOD=7 + 10**9):
    K, S = int(input()), input()
    length = len(S)

    class Combination(object):
        """素数 mod に対する二項係数の計算"""

        __slots__ = ["mod", "fact", "factinv"]

        def __init__(self, max_val_arg: int = 10**6, mod: int = 10**9 + 7):
            fac = [1]
            inv = []
            fac_append = fac.append
            inv_append = inv.append

            for i in range(1, 1 + max_val_arg):
                fac_append(fac[-1] * i % mod)

            inv_append(pow(fac[-1], -1, mod))
            for i in range(max_val_arg, 0, -1):
                inv_append((i * inv[-1]) % mod)

            self.mod, self.fact, self.factinv = mod, fac, inv[::-1]

        def combination(self, n, r):
            return (
                0
                if n < 0 or r < 0 or r > n
                else self.fact[n] * self.factinv[r] * self.factinv[n - r] % self.mod
            )

    comb, f = Combination(length + K).combination, [1] * (K + 1)
    tmp = 1
    for n in range(K + 1):
        f[n] = (comb(n + length - 1, length - 1) * tmp) % MOD
        tmp = (25 * tmp) % MOD
    g = [1] * (1 + K)
    for n in range(1, K + 1):
        g[n] = (f[n] + 26 * g[n - 1]) % MOD
    return g[K]


print(f_strivore())
