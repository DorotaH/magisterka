import math, sys, re, itertools, pprint, collections, copy

rs, ri, rai, raf = (
    input,
    lambda: int(input()),
    lambda: list(map(int, input().split())),
    lambda: list(map(float, input().split())),
)

n, s = ri(), rs()
a, d = s.count("A"), s.count("D")
if d < a:
    print("Anton")
elif d > a:
    print("Danik")
else:
    print("Friendship")
