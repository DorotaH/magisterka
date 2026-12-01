import sys
import math
from collections import defaultdict, deque, Counter
from copy import deepcopy
from bisect import bisect, bisect_right, bisect_left
from heapq import heapify, heappop, heappush

input = sys.stdin.readline


def RD():
    return input().rstrip()


def F():
    return float(input().rstrip())


def I():
    return int(input().rstrip())


def MI():
    return map(int, input().split())


def MF():
    return map(float, input().split())


def LI():
    return list(map(int, input().split()))


def TI():
    return tuple(map(int, input().split()))


def LF():
    return list(map(float, input().split()))


def Init(H, W, num):
    return [[num for i in range(0, W)] for j in range(0, H)]


def main():
    N = I()
    num, ans = math.ceil(math.sqrt(N)), float("inf")
    for a in range(1, num + 1):
        if N % a == 0:
            b = N // a
            ans = min(ans, b + a - 2)
    print(ans)


def __starting_point():
    main()


__starting_point()
