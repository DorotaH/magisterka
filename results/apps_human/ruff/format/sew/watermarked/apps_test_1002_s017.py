from sys import stdin as cin, stdout as cout
from math import factorial as f
from itertools import combinations as comb

n, d = list(map(int, (cin.readline().split())))
a = list(map(int, (cin.readline().split())))
s = sum(a, 0)
r = d - s - ((n - 1) * 10)
if not r < 0:
    print(int((d - s) / 5))
else:
    print(-1)
