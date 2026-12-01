def answer(n: str) -> str:
    result = sum(int(i) for i in n)
    return "Yes" if result % 9 == 0 else "No"


def main():
    n = input()
    print((answer(n)))


def __starting_point():
    main()


__starting_point()
