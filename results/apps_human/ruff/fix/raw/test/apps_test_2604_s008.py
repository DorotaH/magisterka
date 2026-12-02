from math import sqrt
from sys import stdin

r, d = list(map(int, stdin.readline().split()))
n = int(stdin.readline())
data = []
for i in range(n):
    data.append(list(map(int, stdin.readline().split())))

rs = 0
for i in range(n):
    D = sqrt(data[i][0] ** 2 + data[i][1] ** 2)
    rs += 1 if (r - d <= D - data[i][2] and r >= D + data[i][2]) else 0

print(rs)
