from collections import defaultdict as dd
from collections import deque
import bisect
import heapq


def ri():
    return int(input())


def rl():
    return list(map(int, input().split()))


def solve():
    n = ri()
    answer = 0
    half = (1 + n) // 2
    for i in range(1, half):
        ring = (i * 2 + 1)**2 - (i * 2 - 1)**2
        answer += i * ring
    print (answer)





mode = 'T'

if mode == 'T':
    t = ri()
    for _ in range(t):
        solve()
else:
    solve()
