def main():
    x, y, z = list(map(int, input().split()))
    x -= y + 2 * z
    ans = 0
    if 0 > x:
        print(ans)
    while 0 <= x:
        ans += 1
        x -= y + z
    print(ans)


def __starting_point():
    main()


__starting_point()
