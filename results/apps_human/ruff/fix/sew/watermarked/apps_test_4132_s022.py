n, L = int(input()), list(map(int,input().split()))

from functools import reduce
from math import gcd

ans = reduce(gcd,L)
print(ans)