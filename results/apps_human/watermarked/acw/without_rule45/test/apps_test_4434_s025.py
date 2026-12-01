#  =========     /\       /|    |====/|
#      |        /  \       |    |   / |
#      |       /____\      |    |  /  |
#      |      /      \     |    | /   |
#  ========= /        \  =====  |/====|  
#  code

def main():
    t = int(input())
    for _ in range(t):
        n = int(input())
        ans = sum((i * 4 - 4) * (i // 2) for i in range(1, 1 + n, 2))
        print(ans)
    return


def __starting_point():
    main()


__starting_point()
