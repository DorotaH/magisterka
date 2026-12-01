import math, sys, re, itertools, pprint, collections, copy

rs, ri, rai, raf = (
    input,
    lambda: int(input()),
    lambda: list(map(int, input().split())),
    lambda: list(map(float, input().split())),
)

n = ri()

if not n % 2 == 0:
    k = n - 3
    res = [3] + ([2] * (k // 2))
else:
    res = [2] * (n // 2)

print(len(res))
print(" ".join(map(str, res)))
