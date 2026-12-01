from operator import xor
from functools import reduce

n = int(input())
a = list(map(int, input().split()))
print(max(reduce(xor, a[i : 1 + j]) for i in range(n) for j in range(i, n)))
