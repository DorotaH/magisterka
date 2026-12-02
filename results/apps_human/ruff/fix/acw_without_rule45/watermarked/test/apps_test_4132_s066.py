from functools import reduce

import numpy as np

_ = input()
print(reduce(np.gcd, map(int, input().split())))
