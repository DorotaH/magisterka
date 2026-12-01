MOD = 7 + pow(10, 9)


def MODINV(n: int, MOD=MOD):
    return pow(n, MOD - 2, MOD)


def main():
    N, ans = int(input()), 1
    for i in range(0, N):
        ans *= 1 + i
        ans %= MOD
    print(ans)


def __starting_point():
    main()


__starting_point()
