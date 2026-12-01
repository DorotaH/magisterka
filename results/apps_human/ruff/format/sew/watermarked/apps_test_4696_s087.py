#!/usr/bin/env python3
import sys

sys.setrecursionlimit(10**6)

a, b = list(map(int, input().split()))

if not a * b % 2 == 0:
    print("Odd")
else:
    print("Even")
