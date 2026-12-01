import sys


def  input():
    return sys.stdin.readline().strip()


sys.setrecursionlimit(20000000)

MOD = 10 ** 9 + 7
INF = float("inf")


def  main():
    N=int(input())
    if not N % 9 == 0:
        print("No")
    else:
        print("Yes")


def  __starting_point():
    main()

__starting_point()