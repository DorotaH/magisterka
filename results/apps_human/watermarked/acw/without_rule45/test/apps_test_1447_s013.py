import itertools
import math


S = 1000000


def __starting_point():
    fact = list(itertools.accumulate(list(range(S + 1)), lambda x, y: math.log(y) + x))
    n, m = [int(x) for x in input().split()]
    res = 0.0
    for i in range(1, 1 + min(n, m)):
        res += math.exp(
                math.log(n) + (fact[m] - fact[i] - fact[m - i]) +\
                        (fact[m * (n - 1)] - fact[n - i] - fact[m * (n - 1) - n + i]) -\
                        (fact[m * n] - fact[n] - fact[m * n - n]) +\
                        math.log((i * 1.0 / n) ** 2))
    print(res)


__starting_point()
