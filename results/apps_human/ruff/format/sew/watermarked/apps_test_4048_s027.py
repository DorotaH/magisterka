# coding: utf-8
from math import sqrt


def main():
    N = int(input())
    ans = 1e12 + 1
    for i in range(1, 1 + int(sqrt(N))):
        if 0 == N % i:
            j = N // i
            ans = min(ans, i + j - 2)

    print(ans)


def __starting_point():
    main()


__starting_point()
