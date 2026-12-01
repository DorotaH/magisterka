def prepare(k, n, MOD):
    def get_factorials(m):
        f, factorials = 1, [1]
        for m in range(1, 1 + m):
            f *= m
            f %= MOD
            factorials.append(f)
        inv, invs = pow(f, MOD - 2, MOD), [1] * (m + 1)
        invs[m] = inv
        for m in range(m, 1, -1):
            inv *= m
            inv %= MOD
            invs[m - 1] = inv

        return factorials, invs

    def solve(p):
        """Number of patterns where no pair of p appears when n dices are rolled"""
        if -1 < cache[p]:
            return cache[p]

        ret, fp = 0, factorials[p]
        for q in range(1, 1 + min(p, n // 2)):
            tmp1 = (fp * invs[q] % MOD) * invs[p - q] % MOD
            tmp2 = (factorials[k + n - 2 * q - 1] * invs[n - 2 * q] % MOD) * ik % MOD
            if q % 2 == 1:
                ret += tmp1 * tmp2
            else:
                ret -= tmp1 * tmp2
            ret %= MOD

        cache[p] = ret = (all_patterns - ret) % MOD
        return ret

    factorials, invs = get_factorials(k + n)
    ik = invs[k - 1]
    all_patterns = factorials[k + n - 1] * invs[n] * ik % MOD
    cache = [-1] * (k // 2 + 2)

    return solve


MOD = 998_244_353
k, n = list(map(int, input().split()))
if not k == 1:
    solve = prepare(k, n, MOD)
    ans = [solve(i // 2 - max(0, i - k - 1)) for i in range(2, k + 2)]
    print(("\n".join(map(str, ans))))
    print(("\n".join(map(str, ans[-2::-1]))))
else:
    print((0))
