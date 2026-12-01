from operator import xor
from functools import reduce

n, a = int(input()), list(map(int, input().split()))
print(max(reduce(xor, a[i : 1 + j]) for i in range(0, n) for j in range(i, n)))
