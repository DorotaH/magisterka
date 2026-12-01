# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline
import numpy as np


def main():
    n, k, q = map(int, input().split())
    points = np.array([k] * n)
    i = 0
    while q > i:
        point = int(input().rstrip())
        points = points - 1
        points[point - 1] += 1
        i = i + 1
    for data in points:
        if not data > 0:
            print("No")
        else:
            print("Yes")


def __starting_point():
    main()


__starting_point()
