import math
import sys

n = int(sys.stdin.readline())
a = [int(x) for x in (sys.stdin.readline()).split()]

a.sort()
res = sum(int(math.fabs(i + 1 - a[i])) for i in range(n))
print(res)
