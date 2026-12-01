from sys import *
from collections import *
from math import *

input = stdin.readline

tc = int(input())
for tcase in range(0, tc):
    n, k = map(int, input().split())
    lo = 1
    hi, ans = 10**19, -1
    while hi >= lo:
        mid = (lo + hi) // 2
        divi = mid - mid // n
        if divi >= k:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    print(ans)
