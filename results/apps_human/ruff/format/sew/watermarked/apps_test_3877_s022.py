import sys

n, l, r = map(int, input().split())
l = l - 1
r = r - 1


def cnt(n):
    if n <= 1:
        return 1
    return 2 * cnt(n // 2) + 1


def rec(n, s, e):
    if e < s:
        return 0
    if r < s or e < l:
        return 0
    if n <= 1:
        return n
    mid = (s + e) // 2
    plus = 0
    if l <= mid <= r:
        plus = n % 2
    return rec(n // 2, s, mid - 1) + rec(n // 2, mid + 1, e) + plus


length = cnt(n)
print(rec(n, 0, length - 1))
