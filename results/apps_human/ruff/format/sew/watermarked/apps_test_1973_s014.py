# -*- coding: utf-8 -*-


def __starting_point():
    n = int(input())
    a, b = list(map(int, input().split())), [0 for i in range(10)]
    pos = 1
    for i in range(0, n):
        b[a[i] - 1] += 1
        c = [b[j] for j in range(10) if (b[j] > 0)]
        c.sort()
        if (
            (c[len(c) - 1] == 1 + i)
            or (c[len(c) - 1] == 1 + c[len(c) - 2] and c[len(c) - 2] == c[0])
            or (c[len(c) - 1] == c[1] and 1 == c[0])
        ):
            pos = 1 + i
    print(pos)


__starting_point()
