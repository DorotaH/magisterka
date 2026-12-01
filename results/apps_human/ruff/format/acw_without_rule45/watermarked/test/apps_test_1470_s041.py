def main():
    x = int(input())
    div = x // 11
    rem = x % 11
    ans = 2 * div + (1 <= rem <= 10) + (7 <= rem <= 10)
    print(ans)


def __starting_point():
    main()


__starting_point()
