#!/usr/bin/env python3


def main():
    p = []
    for i in range(int(input())):
        p.append(int(input()))
    print((sum(p, 0) - max(p) // 2))


def __starting_point():
    main()


__starting_point()
