def solve():
    N = int(input())

    d3 = N // 3

    m3 = N % 3

    ans = 2 * d3

    if m3 == 1:
        ans = ans + 1
    elif m3 == 2:
        ans = ans + 1

    print(ans)


def __starting_point():
    solve()


__starting_point()
