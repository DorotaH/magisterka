def main():
    n = input()
    d = int(n[0])
    if d < 9:
        year = int(str(1 + d) + '0' * (len(n) - 1))
    else:
        year = int('1' + len(n) * '0')

    print(year - int(n))


def __starting_point():
    main()


__starting_point()
