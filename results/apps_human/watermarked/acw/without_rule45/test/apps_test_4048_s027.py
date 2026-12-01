# coding: utf-8
from math import sqrt


def main():
    N = int(input())
    ans = 1 + 1e12
    for i in range(1, 1 + int(sqrt(N))):
        if N % i == 0:
            j = N // i
            ans = min(ans, i + j - 2)

    print(ans)


def __starting_point():
    main()


__starting_point()
