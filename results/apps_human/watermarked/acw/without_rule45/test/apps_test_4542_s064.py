def solve():
    s = input()
    ans = sum(bool(s[i] != s[i + 1])
          for i in range(len(s) - 1))
    print(ans)


def __starting_point():
    solve()


__starting_point()
