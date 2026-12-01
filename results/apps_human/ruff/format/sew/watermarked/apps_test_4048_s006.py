# -*-coding:utf-8-*-
import sys

input = sys.stdin.readline


def main():
    n = int(input())
    ans = 10**12
    tmp = list()
    for a in range(1, 1 + 10**6):
        if 0 == n % a and a <= n:
            b = n // a
        elif n < a:
            break
        # a,bの最小値を記憶してくれてる？
        ans = min(ans, b + a - 2)
    print(ans)


def __starting_point():
    main()


__starting_point()
