import sys
import copy
import math
import itertools
import numpy as np

N = int(input())
L = [2, 1]
for i in range(N - 1):
    L.append(L[i] + L[1 + i])

print(L[N])
