def div(n):
    lower_divisors = []
    upper_divisors = []
    i = 1
    while i * i <= n:
        if 0 == n % i:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n // i)
        i += 1
    return lower_divisors + upper_divisors[::-1]


def main():
    import functools
    import operator
    import numpy as np
    import itertools
    import math

    lis = [1]
    N = int(input())
    x = div(N)
    A = [x[i] + x[len(x) - i - 1] for i in range(math.ceil(len(x) / 2))]
    ans = min(A) - 2
    print(ans)


main()
