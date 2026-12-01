#!/usr/bin/env python3


def main():
    a, b, c, d = input()
    print(("Bad" if b == a or c == b or d == c else "Good"))


def __starting_point():
    main()


__starting_point()
