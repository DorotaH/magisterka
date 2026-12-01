import math
from functools import reduce

n = int(input())
a_list = map(int, input().split())
result = sum(a - 1 for a in a_list)
print(result)
