def main():
    N = int(input())
    ans = 2 * (N // 11)
    n = N % 11
    if n > 6:
        ans = ans + 2
    elif n > 0:
        ans = ans + 1
    print(ans)


def __starting_point():
    main()


__starting_point()
