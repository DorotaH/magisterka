#!/usr/bin/env python3
from sys import stdin, stdout


def rint():
    return list(map(int, stdin.readline().split()))


# lines = stdin.readlines()


n, m = rint()

a = []
b = []
a = list(rint())
b = list(rint())

Max = -(10**1000)
maxi = -1
for i in range(0, n):
    for j in range(m):
        if Max < b[j] * a[i]:
            Max, maxi = a[i] * b[j], i
Max = -pow(10, 1000)
for i in range(0, n):
    if i == maxi:
        continue
    for j in range(m):
        if Max < b[j] * a[i]:
            Max = b[j] * a[i]

print(Max)
