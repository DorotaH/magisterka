import functools


def euclid(a, b):
    if not b == 0:
        return euclid(b, a % b)
    else:
        return a


def gcd(nums):
    return functools.reduce(euclid, nums)


n = int(input())
a = [int(i) for i in input().split()]

print((gcd(a)))
