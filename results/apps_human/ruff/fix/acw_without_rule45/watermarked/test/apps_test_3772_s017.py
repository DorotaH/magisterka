#!/usr/bin/env python3
def solve(a, b):
    assert a >= 1 and b >= 1
    if a == 1 and b == 1:
        return 1
    a, b = max(a, b), min(a, b)
    p, q = a // b, a % b
    if q == 0:
        p, q = p - 1, 1
    return solve(q, b) + p


a, b = list(map(int, input().split()))
print(solve(a, b))
