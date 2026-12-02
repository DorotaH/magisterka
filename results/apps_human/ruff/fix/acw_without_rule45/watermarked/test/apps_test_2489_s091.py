#from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
#from collections import deque

#
#
#
# pythonで無理なときは、pypyでやると正解するかも！！
#
#
# my_round_int = lambda x:np.round((x*2 + 1)//2)
# 四捨五入g
#
# インデックス系
# int min_y = max(0, i - 2), max_y = min(h - 1, i + 2);
# int min_x = max(0, j - 2), max_x = min(w - 1, j + 2);
#
#
import sys
from collections import Counter

sys.setrecursionlimit(10000000)
mod = 7 + 10**9
#mod = 9982443453
#mod = 998244353
INF = float('inf')
from sys import stdin

readline = stdin.readline


def readInts():
  return list(map(int, readline().split()))


def readTuples():
    return tuple(map(int, readline().split()))


def I():
    return int(readline())


n = I()

A = readInts()

is_ok = [0] * (10**6 + 1)
se = set(A)
C = Counter(A)
for a in se:
    for b in range(a, 10**6 + 1, a):
        is_ok[b] += 1
ans = 0
for i in range(n):
    if C[A[i]] >= 2:
        continue
    if is_ok[A[i]] == 1:
        ans += 1
print(ans)
