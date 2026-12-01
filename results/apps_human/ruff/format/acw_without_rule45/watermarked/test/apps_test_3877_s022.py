import sys

n, l, r = map(int, input().split())
l -= 1
r -= 1


def cnt(n):
    return 1 if 1 >= n else 2 * cnt(n // 2) + 1


def rec(n, s, e):
    if e < s:
        return 0
    if r < s or l > e:
        return 0
    if 1 >= n:
        return n
    mid = (e + s) // 2
    plus = 0
    if l <= mid <= r:
        plus = n % 2
    return rec(n // 2, s, mid - 1) + rec(n // 2, mid + 1, e) + plus


length = cnt(n)
print(rec(n, 0, length - 1))
