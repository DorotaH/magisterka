from math import *
import sys


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


n = mint()
a, b = [0] * 256, [0] * 256
for k in range(0, n):
    # print(a[ord('a'):ord('z')+1])
    for i in range(ord("a"), 1 + ord("z")):
        b[i] = min(a[i], 1)
    i, s = 0, list(minp())
    l, q = len(s), 0
    while l > i:
        j = i + 1
        while j < l and s[i] == s[j]:
            j += 1
        z = ord(s[i])
        w = j - i
        if i == 0:
            q = w
            if l == j:
                w += (1 + w) * a[z]
            elif 0 != a[z]:
                w = w + 1
        elif j == l:
            w += 1
            if s[0] == s[-1]:
                w += q
        b[z] = max(b[z], w)
        i = j
    a, b = b, a
print(max(a))
