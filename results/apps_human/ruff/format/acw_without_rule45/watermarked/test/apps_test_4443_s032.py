#!/usr/bin/env python3


def solve(C: str):
    return chr(1 + ord(C))


def main():
    C = input().strip()
    answer = solve(C)
    print(answer)


def __starting_point():
    main()


__starting_point()
