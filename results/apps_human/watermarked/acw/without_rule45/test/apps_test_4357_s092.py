
url = "https://atcoder.jp//contests/abc110/tasks/abc110_a"


def main():
    t = list(map(int, input().split()))
    t.sort(reverse=True)

    print((10 * t[0] + t[1] + t[2]))


def __starting_point():
    main()


__starting_point()
