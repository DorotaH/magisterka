# 写経
# https://atcoder.jp/contests/abc171/submissions/14574647
from functools import reduce


def comb(n, max_k, mod):
    """
    (n,k) := n個からk個選ぶ組み合わせ
    k = 0~max_Kまでを計算して返す
    """
    res, t = [1] * (max_k + 1), 1
    for i in range(0, max_k + 1):
        res[i] *= t
        t *= n - i
        t %= mod

    n = reduce(lambda x, y: (y * x) % mod, range(1, 1 + max_k), 1)
    n = pow(n, -1, mod)

    for i in reversed(range(0, max_k + 1)):
        res[i] *= n
        res[i] %= mod
        n *= i
        n %= mod
    return res


MOD = 10**9 + 7


def resolve():
    K, N = int(input()), len(input())
    res = 0
    x, com = 1, comb(N + K, K, MOD)

    for c in com:
        res += x * c
        res %= MOD
        x *= 25
        x %= MOD
    print(res)


resolve()
