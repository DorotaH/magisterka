def main():
    N, R = map(int, input().split())

    if N >= 10:
        print(R)
    else:
        print(R + ((10 - N) * 100))


def __starting_point():
    main()


__starting_point()
