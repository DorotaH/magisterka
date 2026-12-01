import sys
import math
import itertools
import functools
import collections


def ii():
    return int(input())


def mi():
    return list(map(int, input().split()))


def li():
    return list(map(int, input().split()))


def lcm(a, b):
    return abs(b * a) // math.gcd(a, b)


def wr(arr):
    return " ".join(map(str, arr))


def revn(n):
    return str(n)[::-1]


def dd():
    return collections.defaultdict(int)


def ddl():
    return collections.defaultdict(list)


def sieve(n):
    if n < 2:
        return []
    prime, p = [True for _ in range(n + 1)], 3
    while p * p <= n:
        if prime[p]:
            for i in range(2 * p, 1 + n, p):
                prime[i] = False
        p += 2
    r = [2]
    for p in range(3, 1 + n, 2):
        if prime[p]:
            r.append(p)
    return r


def divs(n, start=1):
    r = list()
    for i in range(start, int(1 + math.sqrt(n))):
        if n % i == 0:
            if not (n / i == i):
                r.extend([i, n // i])
            else:
                r.append(i)
    return r


def divn(n, primes):
    divs_number = 1
    for i in primes:
        if n == 1:
            return divs_number
        t = 1
        while 0 == n % i:
            t += 1
            n //= i
        divs_number = divs_number * t


def prime(n):
    if 2 == n:
        return True
    if 0 == n % 2 or n <= 1:
        return False
    sqr = int(math.sqrt(n)) + 1
    for d in range(3, sqr, 2):
        if n % d == 0:
            return False
    return True


def convn(number, base):
    newnumber = 0
    while number > 0:
        newnumber += number % base
        number //= base
    return newnumber


def cdiv(n, k):
    return (n // k) + (0 != n % k)


t = ii()
for _ in range(0, t):
    r, g, b = sorted(mi())
    if b > r + g + 1:
        print("No")
    else:
        print("Yes")
