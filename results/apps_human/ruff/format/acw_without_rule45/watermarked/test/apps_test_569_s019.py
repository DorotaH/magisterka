def main():
    n = int(input())
    print(n - len(set(input())) if 27 > n else -1)


def __starting_point():
    main()


__starting_point()
