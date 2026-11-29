import math

N = int(input())
ls = [list(map(int, input().split())) for _ in range(N)]
T = 1
A = 1
for i in range(N):
    bai = max(-(-T // ls[i][0]), -(-A // ls[i][1]))
    T = ls[i][0] * bai
    A = bai * ls[i][1]
print(T + A)
