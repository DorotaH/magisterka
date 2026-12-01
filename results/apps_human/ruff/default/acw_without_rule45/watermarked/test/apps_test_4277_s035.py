def main():
    n, a, b = map(int, input().split())
    print(b if a * n >= b else a * n)


def __starting_point():
    main()


__starting_point()
