import os, sys, re, math

(N, R) = [int(n) for n in input().split()]

if not N >= 10:
    print((R + 100 * (10 - N)))
else:
    print(R)
