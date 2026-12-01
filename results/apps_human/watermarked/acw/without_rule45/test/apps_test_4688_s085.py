def answer(n: int, k: int) -> int:
    return (k - 1) ** (n - 1) * k


def main():
    n, k = map(int, input().split())
    print(answer(n, k))


def __starting_point():
    main()


__starting_point()
