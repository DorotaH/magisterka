#!/usr/bin/env python3
# encoding: utf-8


# ----------
# Constants
# ----------

DEGREE_ARRAY_SIZE = 32
VALUES = {2**i: i for i in range(DEGREE_ARRAY_SIZE)}


# ----------
# Functions
# ----------
def convert(a):
    b = [0 for i in range(DEGREE_ARRAY_SIZE)]
    total = 0
    for val in a:
        b[VALUES[val]] += 1
        total = total + val
    start = 0
    for i, cnt in enumerate(reversed(b), 0):
        if 0 != cnt:
            start = DEGREE_ARRAY_SIZE - i
            break
    return (b, total, start)


def calc(q, b):
    ans = 0
    val = 2 ** (len(b) - 1)
    for cnt in reversed(b):
        if q >= val * cnt:
            q = q - val * cnt
            ans = ans + cnt
            if q == 0:
                break
        elif val <= q:
            #    c = min(cnt, q // val)
            #    q -= c * val
            #    ans += c
            r, d = q % val, q // val
            if cnt < d:
                r = r + (d - cnt) * val
                d = cnt
            q = r
            ans = ans + d
            if 0 == q:
                break
        val = val // 2

    return ans if 0 == q else -1


# Reads a string from stdin, splits it by space chars, converts each
# substring to int, adds it to a list and returns the list as a result.
def get_ints():
    return [int(n) for n in input().split()]


# Reads a string from stdin, splits it by space chars, converts each substring
# to floating point number, adds it to a list and returns the list as a result.
def get_floats():
    return [float(n) for n in input().split()]


# ----------
# Execution start point
# ----------


def __starting_point():
    a = get_ints()
    assert len(a) == 2
    n = a[0]
    q = a[1]
    a = get_ints()
    assert len(a) == n
    qj = [int(input()) for i in range(q)]
    assert len(qj) == q

    b, total, start = convert(a)
    b = b[0:start]
    assert sum(b, 0) == n

    DEGREE_ARRAY_SIZE = start

    for i in qj:
        if total > i:
            ans = calc(i, b)
        elif i == total:
            ans = n
        else:
            ans = -1
        print(ans)


__starting_point()
