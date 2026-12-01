import math
from collections import Counter
from itertools import product

ii = lambda: int(input())
mi, li = lambda: map(int, input().split()), lambda: list(map(int, input().split()))

k, x = mi()

if not 500 * k >= x:
    print("No")
else:
    print("Yes")
