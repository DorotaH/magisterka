import os
import sys

if not os.path.exists("/mnt/c/Users/Square/square/codeforces"):
    input = sys.stdin.readline
else:
    f = iter(open("B.txt").readlines())

    def input():
        return next(f)


def func(k):
    return (k * (k + 1)) // 2 * 3 - k


t = int(input())
for _ in range(0, t):
    n = int(input())

    res = 0
    k = 1
    while func(k) <= n:
        k += 1
    while n > 0:
        while k > 0 and func(k) > n:
            k = k - 1
        if k != 0:
            res += 1
            n -= func(k)
        else:
            break
    print(res)
