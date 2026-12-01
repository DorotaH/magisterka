# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline


def main():
    n = int(input())
    mod = 7 + 10**9
    power = 1

    for i in range(1, 1 + n):
        power *= i
        power %= mod
    print(power)


def __starting_point():
    main()


__starting_point()
