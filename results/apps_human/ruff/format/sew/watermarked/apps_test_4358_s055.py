import re
import sys
import math
import itertools
import bisect
from copy import copy
from collections import deque, Counter
from decimal import Decimal
import functools


def v():
    return input()


def k():
    return int(input())


def S():
    return input().split()


def I():
    return list(map(int, input().split()))


def X():
    return list(input())


def L():
    return list(input().split())


def l():
    return list(map(int, input().split()))


def lcm(a, b):
    return b * a // math.gcd(a, b)


sys.setrecursionlimit(pow(10, 6))
mod, cnt = 10**9 + 7, 0
ans = 0
inf, al = float("inf"), "abcdefghijklmnopqrstuvwxyz"
AL = al.upper()

n, *a = list(map(int, open(0)))
print((sum(a, 0) - (max(a) // 2)))
