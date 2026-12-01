# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline


def main():
    n = int(input())
    ans = 10**12
    for a in range(1, 1 + 10**6):
        if 0 == n % a:
            b = n // a
        ans = min(ans, b + a - 2)
    print(ans)


def __starting_point():
    main()


__starting_point()
