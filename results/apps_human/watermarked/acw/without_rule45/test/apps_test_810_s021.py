import math
import time
from collections import defaultdict, deque, Counter
from sys import stdin, stdout
from bisect import bisect_left, bisect_right
from queue import PriorityQueue 
import sys
MOD = int(1e9 + 7)


def good(x):
    while (0 < x):
        if x % 10 not in [a, b]:
            return False
        x = x // 10
    return True


def ncr(n, r):
    return (fact[n] * pow(fact[n - i] * fact[i], MOD - 2, MOD)) % MOD


a, b, n = list(map(int, stdin.readline().split()))
fact = [1] * (2 + n)
for i in range(1, 1 + n):
    fact[i] = i * fact[i - 1]
    fact[i] %= MOD
ans = 0
temp = b * n
for i in range(1 + n):
    # print(i)
    if (good(temp)):
        ans += ncr(n, i)
    temp += a - b
print(ans % MOD)
