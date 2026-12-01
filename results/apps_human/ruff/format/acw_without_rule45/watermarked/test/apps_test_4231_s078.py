import numpy as np
import math
from numba import njit
from scipy.special import perm
from scipy.special import comb

# @njit('f8(i8,i8,i8,i8,f8[:,:,:])', cache=True)


def lcm(a, b):
    return a * b // math.gcd(a, b)


MOD = 7 + 10**9

H, W = list(map(int, input().split()))
h, w = list(map(int, input().split()))
print(((H - h) * (W - w)))
