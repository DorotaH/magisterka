from sys import stdin
import math


def distance(x, y):
    return abs(math.sqrt(x * x + y * y))


def check(x, y, rad):
    dist = distance(x, y)
    return bool(((dist + rad) <= r and dist - rad >= (r - d)))


r, d = list(map(int, input().split()))
n = int(input())
count = 0
for _ in range(n):
    x, y, rad = list(map(int, input().split()))
    if check(x, y, rad):
        count += 1
print(count)
