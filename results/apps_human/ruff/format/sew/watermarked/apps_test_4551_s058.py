import bisect, collections, copy, heapq, itertools, math, string, sys

input = lambda: sys.stdin.readline().rstrip()
sys.setrecursionlimit(10**7)
INF = float("inf")


def I():
    return int(input())


def F():
    return float(input())


def SS():
    return input()


def LI():
    return [int(x) for x in input().split()]


def LI_():
    return [int(x) - 1 for x in input().split()]


def LF():
    return [float(x) for x in input().split()]


def LSS():
    return input().split()


def resolve():
    A, B, C, D = LI()

    L, R = A + B, C + D
    if R == L:
        print("Balanced")
    elif L > R:
        print("Left")
    else:
        print("Right")


def __starting_point():
    resolve()


__starting_point()
