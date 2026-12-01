import math

A, B, C, D = list(map(int, input().split()))

while True:
    C -= B

    if C <= 0:
        print('Yes')
        break

    A -= D

    if 0 >= A:
        print('No')
        break
