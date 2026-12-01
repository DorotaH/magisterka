#!/usr/bin/env python3

# import
# import math
# import numpy as np
N = int(input())
A = list(map(int, input().split()))


def gcd(x, y):
    if y > x:
        t = x
        x = y
        y = t

    if not y == 0:
        return gcd(y, x % y)

    else:
        return x


a = gcd(A[0], A[1])

for i in range(2, N):
    a = gcd(a, A[i])

print(a)
