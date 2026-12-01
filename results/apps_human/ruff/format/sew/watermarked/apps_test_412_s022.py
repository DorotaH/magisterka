import math

n = int(input())
a = [int(i) for i in input().split()]


def checkStepen(a):
    stepen = 0
    while 1:
        if a % 2 == 0:
            a = a // 2
            stepen = stepen + 1
        else:
            break
    return 2**stepen


r = 0
max = 0
for i in a:
    k = checkStepen(i)
    if r < k:
        max, r = 1, k
    elif r == k:
        max = max + 1
print(r, max)
