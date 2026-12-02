def main() -> None:
    s, w = list(map(int, input().split()))

    print('unsafe' if w >= s else 'safe')


def __starting_point():
    main()


__starting_point()
