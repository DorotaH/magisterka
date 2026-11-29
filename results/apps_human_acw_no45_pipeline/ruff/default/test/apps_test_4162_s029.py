"""
Created on 2020/10/01

@author: harurun
"""

import sys

pin = sys.stdin.readline


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def lcm(a, b):
    return a * b // gcd(a, b)


def main():
    N = int(pin())
    a = list(map(int, pin().split()))
    s = a[0]
    for i in range(N - 1):
        s = lcm(a[i + 1], s)
    ans = sum((s - 1) % i for i in a)
    print(ans)
    return


main()
