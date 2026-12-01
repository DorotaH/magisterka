import math
from functools import reduce

N, A = int(input()), list(map(int, input().split()))

print(reduce(math.gcd, A))
