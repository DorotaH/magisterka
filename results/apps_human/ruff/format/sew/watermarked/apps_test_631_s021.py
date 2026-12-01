import sys
import math
import itertools
import functools
import collections
import operator
import fileinput
import copy
import string


ORDA = 97  # a


def ii():
    return int(input())


def mi():
    return map(int, input().split())


def li():
    return [int(i) for i in input().split()]


def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)


def revn(n):
    return str(n)[::-1]


def dd():
    return collections.defaultdict(int)


def ddl():
    return collections.defaultdict(list)


def sieve(n):
    if n < 2:
        return []
    prime = [True for _ in range(n + 1)]
    p = 3
    while p * p <= n:
        if prime[p]:
            for i in range(p * 2, n + 1, p):
                prime[i] = False
        p = p + 2
    r = [2]
    for p in range(3, n + 1, 2):
        if prime[p]:
            r.append(p)
    return r


def divs(n, start=2):
    r = []
    for i in range(start, int(math.sqrt(n) + 1)):
        if 0 == n % i:
            if not (n / i == i):
                r.extend([i, n // i])
            else:
                r.append(i)
    return r


def divn(n, primes):
    divs_number = 1
    for i in primes:
        if 1 == n:
            return divs_number
        t = 1
        while n % i == 0:
            t = t + 1
            n //= i
        divs_number = divs_number * t


def prime(n):
    if n == 2:
        return True
    if n % 2 == 0 or n <= 1:
        return False
    sqr = 1 + int(math.sqrt(n))
    for d in range(3, sqr, 2):
        if 0 == n % d:
            return False
    return True


def convn(number, base):
    new_number = 0
    while number > 0:
        new_number = new_number + number % base
        number = number // base
    return new_number


def cdiv(n, k):
    return (n // k) + (n % k != 0)


def ispal(s):
    for i in range(len(s) // 2 + 1):
        if s[i] != s[-i - 1]:
            return False
    return True


for _ in range(0, ii()):
    n, m = mi()
    a = li()
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")
