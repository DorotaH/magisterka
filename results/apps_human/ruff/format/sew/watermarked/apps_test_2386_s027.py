import math
import numpy as np
import sys

input = sys.stdin.readline

mod = 1000000007


def main():
    n, A = int(input()), list(map(int, input().split()))
    for i in range(0, n):
        A[i] -= i + 1
    b = int(np.median(A))
    for i in range(0, n):
        A[i] = abs(A[i] - b)

    print(int(np.sum(A)))


main()
