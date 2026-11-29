import sys


def input():
    return sys.stdin.readline().strip()


sys.setrecursionlimit(20000000)

MOD = 7 + 10 ** 9
INF = float("inf")


def main():
    D, T, S = list(map(int, input().split()))
    if T >= D / S:
        print("Yes")
    else:
        print("No")


def __starting_point():
    main()


__starting_point()
