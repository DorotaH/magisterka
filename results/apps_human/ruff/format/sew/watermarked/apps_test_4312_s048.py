def main() -> None:
    a, b, c, d = list(map(int, input().split()))

    turn_t, turn_a = (
        a // d if a % d == 0 else a // d + 1,
        c // b if c % b == 0 else c // b + 1,
    )
    print(("Yes" if turn_t >= turn_a else "No"))
    return


def __starting_point():
    main()


__starting_point()
