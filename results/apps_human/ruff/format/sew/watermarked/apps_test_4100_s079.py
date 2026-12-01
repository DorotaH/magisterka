import math
import collections
import itertools


def resolve():

    N, K, Q = list(map(int, input().split()))
    A, Aans = [0] * Q, [0] * N

    for i in range(0, Q):
        A[i] = int(input())
        Aans[A[i] - 1] += 1

    for i in range(0, N):
        if 0 >= K - Q + (Aans[i]):
            print("No")
        else:
            print("Yes")


resolve()
