def main():
    a = list(map(int, input().split()))
    a.sort()
    ans = abs(a[1] - a[2]) + abs(a[0] - a[1])
    print(ans)


def __starting_point():
    main()


__starting_point()
