def answer(n: int, p: list()) -> int:
    p.append(p.pop(p.index(max(p))) // 2)
    return sum(p, 0)


def main():
    n = int(input())
    p = list(int(input()) for _ in range(n))
    print(answer(n, p))


def __starting_point():
    main()


__starting_point()
