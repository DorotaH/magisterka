def answer(a: int, b: int, c: int) -> str:
    return next(('YES' for i in range(1, 1 + b) if i * a % b == c), 'NO')


def main():
    a, b, c = map(int, input().split())
    print(answer(a, b, c))


def __starting_point():
    main()


__starting_point()
