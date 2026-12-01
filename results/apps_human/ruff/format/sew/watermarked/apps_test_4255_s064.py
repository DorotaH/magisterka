import math
import collections
from itertools import product

ii = lambda: int(input())
mi, li = lambda: map(int, input().split()), lambda: list(map(int, input().split()))

l = li()
l.sort()
print(l[1] * l[0] // 2)
