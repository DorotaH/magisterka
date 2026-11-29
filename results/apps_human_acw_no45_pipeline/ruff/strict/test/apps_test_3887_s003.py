#!/usr/bin/env python3


def main():
    s = input().split()
    n = int(s[-1])
    xs = [1] + [int("1" + x) for x in s[1:-2:2]]

    d = sum(xs) - n
    if 0 < d:
        for i, x in enumerate(xs):
            if d == 0:
                break
            if 0 > x:
                xs[i] = -min(n, 1 + d)
                d += 1 + xs[i]
    elif 0 > d:
        for i, x in enumerate(xs):
            if d == 0:
                break
            if 0 < x:
                xs[i] = min(n, 1 + -d)
                d += xs[i] - 1

    if sum(xs) == n:
        print("Possible")
        print(
            "{} = {}".format(
                " ".join(str(abs(x)) + ("+ " if 0 < x else "- ") for x in xs)[2:], n
            )
        )
    else:
        print("Impossible")


def __starting_point():
    main()


__starting_point()
