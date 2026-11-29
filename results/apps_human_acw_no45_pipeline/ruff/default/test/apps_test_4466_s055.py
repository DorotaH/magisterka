def answer(x: int, y: int, z: int) -> int:
    return len(range(y + 2 * z, 1 + x, y + z))


def main():
    x, y, z = map(int, input().split())
    print(answer(x, y, z))


def __starting_point():
    main()


__starting_point()
