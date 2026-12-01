def main():
    n, m = list(map(int, input().split()))
    res = 1.0 if n == 1 == m else (2 * n * m - n - m) / (n * m - 1) / n

    print("{:.16f}".format(res))


def __starting_point():
    main()


__starting_point()
