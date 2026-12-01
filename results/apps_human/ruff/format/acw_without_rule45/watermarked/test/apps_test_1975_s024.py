import sys

tmp = list(map(int, input().split()))
m = tmp[0]
n = tmp[1]

print(m + n - 1)

for i in range(1, 1 + m):
    print(i, 1)

for i in range(2, 1 + n):
    print(1, i)
