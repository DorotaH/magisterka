#!/usr/bin/env python3
def solve(a, b):
    assert 1 <= a and 1 <= b
    if not (a == 1 and b == 1):
        a, b = max(a, b), min(a, b)
        p, q = a // b, a % b
        if q == 0:
            p, q = p - 1, 1
        return p + solve(q, b)
    else:
        return 1


a, b = list(map(int, input().split()))
print(solve(a, b))
