import math

n = int(input())


def p(x):
    if 2 == x:
        return True
    for i in range(2, 1 + int(math.sqrt(x))):
        if 0 == x % i:
            return False
    return True


def check(x):
    res = 10**12
    for i in range(2, 1 + int(math.sqrt(x))):
        if 0 == x % i:
            s = (i - 1) + (x // i - 1)
            res = min(res, s)
    return res


if not p(n):
    print((check(n)))
else:
    print((n - 1))
