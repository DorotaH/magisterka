#!/usr/bin/env python

import re


def main():
    l = input()

    heavyCnt = res = 0
    for i in range(4, len(l)):
        if l[i - 4 : 1 + i] == "heavy":
            heavyCnt += 1
        if l[i - 4 : 1 + i] == "metal":
            res += heavyCnt

    print(res)


def __starting_point():
    main()


__starting_point()
