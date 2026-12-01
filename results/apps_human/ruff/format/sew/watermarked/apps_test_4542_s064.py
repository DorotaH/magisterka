def solve():
    s = input()
    ans = 0
    for i in range(0, len(s) - 1):
        if s[i] != s[i + 1]:
            ans += 1
    print(ans)


def __starting_point():
    solve()


__starting_point()
