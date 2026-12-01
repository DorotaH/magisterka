import math


def f(m):
    if m < 8:
        return (m, m)
    c = math.floor(m ** (1.0 / 3))
    if not (c**3 <= m and m < (1 + c) ** 3):
        if (1 + c) ** 3 <= m and m < (2 + c) ** 3:
            c = 1 + c
        elif (c - 1) ** 3 <= m and c**3 > m:
            c = c - 1
        else:
            assert False
    ans1, x1 = f(m - c**3)
    ans2, x2 = f(c**3 - 1 - (c - 1) ** 3)
    return max((ans1 + 1, x1 + c**3), (1 + ans2, (c - 1) ** 3 + x2))


def __starting_point():
    m = int(input())

    print(*f(m))


__starting_point()
