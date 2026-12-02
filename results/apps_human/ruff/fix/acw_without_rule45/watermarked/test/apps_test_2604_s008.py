from math import sqrt
from sys import stdin

r, d = list(map(int, stdin.readline().split()))
n = int(stdin.readline())
data = [list(map(int, stdin.readline().split())) for _ in range(n)]
rs = 0
for i in range(n):
    D = sqrt(data[i][1] ** 2 + data[i][0] ** 2)
    rs += 1 if (r - d <= D - data[i][2] and r >= data[i][2] + D) else 0

print(rs)
