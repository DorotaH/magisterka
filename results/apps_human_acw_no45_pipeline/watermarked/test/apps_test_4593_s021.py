def answer(x: int) -> int:
    if 4 > x :
        return 1

    result = 1
    for b in range(2, 1 + x):
        for p in range(2, 1 + x):
            exp = pow(b, p)
            if exp <= x:
                result = max(result, exp)
            else:
                break

    return result


def main():
    x = int(input())
    print((answer(x)))


def __starting_point():
    main()


__starting_point()
