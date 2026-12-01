import sys


def solve():
    s = input()

    if not is_subst(s, "heidi"):
        print("NO")
    else:
        print("YES")


def is_subst(s, t):
    tlen, slen = len(t), len(s)
    cnt = 0

    l = 0

    for i in range(tlen):
        for j in range(l, slen):
            if s[j] == t[i]:
                l = j + 1
                cnt = cnt + 1
                break
        else:
            l = slen

    return cnt == tlen


def __starting_point():
    solve()


__starting_point()
