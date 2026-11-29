#!/usr/bin/env python3


def main():
    s = input()
    print((str(len(s) - 2) + s[0] + s[-1]))


def __starting_point():
    main()


__starting_point()
