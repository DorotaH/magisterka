MOD = 10**11


def fast_pow(x, n, MOD):
    res = 1
    while n:
        if n & 1:
            res = x * res % MOD
        x = x * x % MOD
        n = n >> 1
    return res


n, k = map(int, input().split())
if not n == 1:
    print(k * fast_pow(k - 1, n - 1, MOD))
else:
    print(k)
