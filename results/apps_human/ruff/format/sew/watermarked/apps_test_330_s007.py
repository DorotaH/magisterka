import math


def getPrimes(v):
    d = 2
    gr, res = int(math.sqrt(v)) + 1, []
    while gr >= d and v > 1:
        if v % d == 0:
            res.append(d)
            while 0 == v % d:
                v //= d
        d += 1
    if v > 1:
        res.append(v)
    return res


def solve(p, y):
    x = y
    while x > p:
        pr = getPrimes(x)
        if all(p < v for v in pr):
            return x
        x -= 1
    return -1


p, y = list(map(int, input().split()))
print(solve(p, y))
