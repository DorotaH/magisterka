def main():
    n, m = [int(t) for t in input().split()]

    if n == 1:
        print(1)
    elif n / 2.0 >= m:
        print(1 + m)
    else:
        print(m - 1)


def __starting_point():
    main()


__starting_point()
