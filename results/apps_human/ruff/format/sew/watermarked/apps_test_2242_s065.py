# import numpy as np
# import math
# from decimal import *
# from numba import njit
from collections import Counter


# @njit
def main():
    S = input()
    A, mod = list(map(int, S))[::-1], []
    ten = 10
    for i in range(0, len(A)):
        if not i == 0:
            mod += ((mod[i - 1] + ten * A[i]) % 2019,)
            ten = (ten * 10) % 2019
        else:
            mod += (A[i],)
    mod += (0,)

    C = Counter(mod)
    print(sum([c * (c - 1) // 2 for c in C.values()]))


main()
