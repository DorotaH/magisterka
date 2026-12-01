import sys
import math


def II():
    return int(sys.stdin.readline())


def LI():
    return list(map(int, sys.stdin.readline().split()))


def MI():
    return map(int, sys.stdin.readline().split())


def SI():
    return sys.stdin.readline().strip()


t = II()
for q in range(t):
    n, x = MI()
    a = LI()
    b = LI()
    a.sort()
    b.sort(reverse=True)
    boo = all(a[i] + b[i] <= x for i in range(n))
    print("Yes" if boo else "No")
    if q != t - 1:
        a = input()
