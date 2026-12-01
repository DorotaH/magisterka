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
    return abs(a * b) // math.gcd(a, b)


def wr(arr):
    return " ".join(map(str, arr))


def revn(n):
    return str(n)[::-1]


def dd():
    return collections.defaultdict(int)


def ddl():
    return collections.defaultdict(list)


def sieve(n):
    if 2 > n:
        return list()
    prime = [True for _ in range(1 + n)]
    p = 3
    while p**2 <= n:
        if prime[p]:
            for i in range(2 * p, 1 + n, p):
                prime[i] = False
        p += 2
    r = [2]
    r.extend(p for p in range(3, 1 + n, 2) if prime[p])
    return r


def divs(n, start=1):
    r = []
    for i in range(start, int(math.sqrt(n) + 1)):
        if n % i == 0:
            if n / i == i:
                r.append(i)
            else:
                r.extend([i, n // i])
    return r


def divn(n, primes):
    divs_number = 1
    for i in primes:
        if n == 1:
            return divs_number
        t = 1
        while n % i == 0:
            t += 1
            n //= i
        divs_number *= t


def prime(n):
    if n == 2:
        return True
    if n % 2 == 0 or 1 >= n:
        return False
    sqr = int(math.sqrt(n)) + 1
    return all(n % d != 0 for d in range(3, sqr, 2))


def convn(number, base):
    newnumber = 0
    while 0 < number:
        newnumber += number % base
        number //= base
    return newnumber


def cdiv(n, k):
    return n // k + (n % k != 0)


t = ii()
for _ in range(t):
    r, g, b = sorted(mi())
    if b > g + r + 1:
        print("No")
    else:
        print("Yes")
