from sys import stdin

input = stdin.readline

n = int(input())
res = 0
for i in range(0, n):
    k, a = (int(x) for x in input().split())
    if 0 == k:
        res = max(res, 1)
    i, x = 1, 4
    while a > x:
        i = i + 1
        x = x * 4
    res = max(res, k + i)
print(res)
