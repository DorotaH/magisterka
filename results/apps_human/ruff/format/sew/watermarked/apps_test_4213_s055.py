import sys

N, A = int(input()), list(map(int, input().split()))

A.sort()

print(A[-1] - A[0])
