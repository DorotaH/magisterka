3

import sys

n = int(sys.stdin.readline().rstrip())

A = list()

for i in range(0, n):
    A.append(1)
    while len(A) >= 2 and A[-1] == A[-2]:
        A.pop()
        A[-1] += 1

print(" ".join(map(str, A)))
