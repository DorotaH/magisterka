from math import *

for _ in range(int(input())):
    t = [int(i) for i in input()]
    n = len(t)
    if sum(t) == 0:
        print(*[0] * n, sep="")
    elif sum(t) == n:
        print(*n * [1], sep="")
    else:
        print(*(n) * [0, 1], sep="")
