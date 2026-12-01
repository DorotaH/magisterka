def main() -> None:
    a, b, c, d = list(map(int, input().split()))

    turn_t = a // d if a % d == 0 else 1 + a // d
    turn_a = c // b if c % b == 0 else 1 + c // b
    print(('Yes' if turn_t >= turn_a else 'No'))
    return


def __starting_point():
    main()


__starting_point()
