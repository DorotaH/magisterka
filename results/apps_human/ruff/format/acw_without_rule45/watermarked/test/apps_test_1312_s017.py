def main():
    n, m = list(map(int, input().split()))
    n, r = divmod(n, m)
    print(" ".join((m - r) * [str(n)] + [str(1 + n)] * r))


def __starting_point():
    main()


__starting_point()
