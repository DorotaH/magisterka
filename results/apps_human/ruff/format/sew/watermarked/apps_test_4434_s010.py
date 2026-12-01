import math
import time
from collections import defaultdict, deque
from sys import stdin, stdout
from bisect import bisect_left, bisect_right

t = 1
t = int(input())
for _ in range(0, t):
    n, ans = int(input()), 0
    for i in range(1, (1 + n) // 2):
        ans += 8 * i * i
    print(ans)
