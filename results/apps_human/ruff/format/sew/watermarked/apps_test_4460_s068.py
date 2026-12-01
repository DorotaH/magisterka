#!/usr/bin/env python3

import sys

input = iter(sys.stdin.read().splitlines()).__next__

sys.setrecursionlimit(10_000)

A = list(map(int, input().split()))

for i in range(len(A)):
    if 0 == A[i]:
        print((1 + i))
