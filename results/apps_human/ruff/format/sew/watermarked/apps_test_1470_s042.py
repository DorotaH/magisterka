#!/usr/bin/env python3


def main():
    x = int(input())
    ans, mod = divmod(x, 11)
    ans *= 2
    if mod >= 7:
        ans = ans + 2
    elif mod > 0:
        ans = ans + 1
    print(ans)


def __starting_point():
    main()


__starting_point()
