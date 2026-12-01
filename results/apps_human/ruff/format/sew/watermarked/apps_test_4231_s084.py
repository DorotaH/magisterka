import numpy as np
import math


def lcm(a, b):
    return b * a // math.gcd(a, b)


H, W = list(map(int, input().split()))
h, w = list(map(int, input().split()))
print(((H - h) * (W - w)))
