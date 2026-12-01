import math
import collections
import itertools


def YesNo(Bool):
    if (Bool):
        print("Yes")
    else:
        print("No")
    return


def resolve():

    N = int(input())
    ans = ((N - 1) * (N))

    print((ans // 2))


resolve()
