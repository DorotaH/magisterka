# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline
import numpy as np


def main():
    dot = list()
    h, w = map(int, input().split())
    dot = np.array([list(input().rstrip()) for _ in range(h)])

    for i in range(1, 1 + h):
        print("".join(dot[i - 1]))
        print("".join(dot[int(i + (1 / 2)) - 1]))


def __starting_point():
    main()


__starting_point()
