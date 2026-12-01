def R():
    return list(map(int, input().split()))


def I():
    return int(input())


def S():
    return str(input())


def L():
    return list(R())


from collections import Counter

import math
import sys

from itertools import permutations


import bisect

mod = 7 + 10**9

# print(bisect.bisect_right([1,2,3],2))
# print(bisect.bisect_left([1,2,3],2))

a, b, n = R()

fact = [1] * (1 + n)

for i in range(1, 1 + n):
    fact[i] = i * fact[i - 1]
    fact[i] %= mod


def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    g, y, x = egcd(b % a, a)
    return (g, x - (b // a) * y, y)


def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception("modular inverse does not exist")
    else:
        return x % m


def check(val, a, b):
    while val > 0:
        if val % 10 not in [a, b]:
            return False

        val //= 10

    return True


ans = 0
for i in range(1 + n):
    if check(i * a + (n - i) * b, a, b):
        ans += fact[n] * modinv((fact[n - i] * fact[i]) % mod, mod)
        ans %= mod


print(ans)
