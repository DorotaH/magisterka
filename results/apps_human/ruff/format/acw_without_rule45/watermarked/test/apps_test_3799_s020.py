import collections


def solve():
    s = input()
    if s[0] == s[-1] and len(s) % 2 == 0 or s[0] != s[-1] and len(s) % 2 != 0:
        print("First")
    else:
        print("Second")


def __starting_point():
    solve()


__starting_point()
