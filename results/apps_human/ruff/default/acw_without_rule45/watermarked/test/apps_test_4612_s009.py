import bisect, collections, copy, heapq, itertools, math, string
import sys


def I():
    # 1 line 1 int
    return int(sys.stdin.readline().rstrip())


def LI():
    # 1 line n int
    return list(map(int, sys.stdin.readline().rstrip().split()))


def S():
    # 1 line 1 string
    return sys.stdin.readline().rstrip()


def LS():
    # 1 line n strings
    return list(sys.stdin.readline().rstrip().split())


(
    A,
    B,
) = LI()
x = B + A

if x % 2 == 0:
    print((x // 2))
else:
    print(((1 + x) // 2))
