def readinput():
    return int(input())


def main(n):
    return 0.5 if n % 2 == 0 else (n // 2 + 1) / n


def __starting_point():
    n = readinput()
    ans = main(n)
    print(ans)


__starting_point()
