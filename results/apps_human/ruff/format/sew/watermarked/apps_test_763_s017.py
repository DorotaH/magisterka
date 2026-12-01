from sys import stdin, stdout
from math import *
from heapq import *
from collections import *


def main():
    n, a = int(stdin.readline()), [0] + [int(x) for x in stdin.readline().split()]
    res, minc = 1, 99999999999999999999999999999
    for x in range(1, 1 + n):
        c = 0
        for i in range(1, 1 + n):
            c += a[i] * (
                abs(i - x)
                + abs(i - 1)
                + abs(1 - x)
                + abs(x - 1)
                + abs(1 - i)
                + abs(i - x)
            )
        if c < minc:
            res = x
            minc = c
    stdout.write(str(minc))
    return 0


def __starting_point():
    main()


__starting_point()
