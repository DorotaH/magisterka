import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines

MAX, MOD = 2 * 10**6 + 10, 10**9 + 7

fac, f_inv = [1] * MAX, [1] * MAX


def prepare(n, mod):
    for i in range(1, 1 + n):
        fac[i] = (i * fac[i - 1]) % mod

    f_inv[n] = pow(fac[n], -1, MOD)
    for i in range(n - 1, 0, -1):
        f_inv[i] = (f_inv[1 + i] * (1 + i)) % MOD


def modcmb(n, r, mod):
    if n < 0 or r < 0:
        return 0
    if r > n:
        return 0

    return f_inv[r] * fac[n] * f_inv[n - r] % mod


def main():
    K, S = int(readline()), readline().strip()
    N = len(S)

    prepare(K + N + 5, MOD)

    inv26, pow26 = pow(26, -1, MOD), pow(26, K, MOD)
    pow25, ans = 1, 0
    for i in range(0, K + 1):
        ans = ans + (modcmb(N - 1 + i, i, MOD) * pow25 * pow26) % MOD
        ans = ans % MOD

        pow25 = pow25 * 25
        pow25 = pow25 % MOD
        pow26 = pow26 * inv26
        pow26 = pow26 % MOD

    print(ans)


def __starting_point():
    main()


__starting_point()
