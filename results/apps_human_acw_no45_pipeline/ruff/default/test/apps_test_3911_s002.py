3

import sys

n = int(sys.stdin.readline().rstrip())

A = []

for _ in range(n):
    A.append(1)
    while 2 <= len(A) and A[-1] == A[-2]:
        A.pop()
        A[-1] += 1

print(" ".join(map(str, A)))
