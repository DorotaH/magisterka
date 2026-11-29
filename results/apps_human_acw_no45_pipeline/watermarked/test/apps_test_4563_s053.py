from sys import stdin, stdout

import bisect

import math


def st():
    return list(stdin.readline().strip())


def inp():
    return int(stdin.readline())


def li():
    return list(map(int, stdin.readline().split()))


def mp():
    return list(map(int, stdin.readline().split()))


def pr(n):
    stdout.write("\n" + str(n))


def soe(limit):
    l = [1] * (1 + limit)
    for i in range(2, 1 + limit):
        if l[i]:
            for j in range(i * i, 1 + limit, i):
                l[j] = 0

    return [i for i in range(2, 1 + limit) if l[i]]


def segsoe(low, high):
    limit = int(high**0.5) + 1
    prime = soe(limit)
    n = high - low + 1
    l = [0] * (1 + n)
    for i in range(len(prime)):
        lowlimit = prime[i] * (low // prime[i])
        if lowlimit < low:
            lowlimit += prime[i]
        if lowlimit == prime[i]:
            lowlimit += prime[i]
        for j in range(lowlimit, high + 1, prime[i]):
            l[j - low] = 1
    for i in range(low, high + 1):
        if not l[i - low] and i != 1:
            print(i)
                

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def power(a, n):
    r = 1
    while n:
        if n & 1:
            r = (a * r)
        a *= a
        n = n >> 1
    return r

    
def solve():
    n = inp()
    a, b = 1, 1
    for _ in range(n):
        x, y = mp()
        d = max((a + x - 1) // x, (y + b - 1) // y)
        a = x * d
        b = y * d
    pr(a + b)


for _ in range(1):
    solve()
    
