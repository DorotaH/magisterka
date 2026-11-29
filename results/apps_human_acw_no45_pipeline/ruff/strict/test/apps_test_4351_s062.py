LI = lambda: list(map(int, input().split()))

N = input()


def main():
    ans = "Yes" if N[0] == N[2] else "No"
    print(ans)


def __starting_point():
    main()


__starting_point()
