R, D = map(int, input().split())
D = R - D
n = int(input())

from math import sqrt

cnt = 0
for _ in range(n):
    x, y, r = map(int, input().split())

    p = x * x + y * y
    if (r + D) ** 2 <= p <= (R - r) ** 2:
        cnt += 1

print(cnt)
