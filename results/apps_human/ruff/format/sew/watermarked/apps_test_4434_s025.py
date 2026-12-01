#  =========     /\       /|    |====/|
#      |        /  \       |    |   / |
#      |       /____\      |    |  /  |
#      |      /      \     |    | /   |
#  ========= /        \  =====  |/====|
#  code


def main():
    t = int(input())
    for _ in range(t):
        n, ans = int(input()), 0
        for i in range(1, 1 + n, 2):
            ans += (4 * i - 4) * (i // 2)
        print(ans)
    return


def __starting_point():
    main()


__starting_point()
