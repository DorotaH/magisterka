def iroha():
    n, a, b = list(map(int, input().split()))
    print((b if b <= n * a else n * a))


def __starting_point():
    iroha()


__starting_point()
