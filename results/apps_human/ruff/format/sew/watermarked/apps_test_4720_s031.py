# -*- coding: utf-8 -*-

n = int(input())
a = [0] * n
b = [0] * n
ans = 0

for i in range(0, n):
    a[i], b[i] = list(map(int, input().split()))

for i in range(0, n):
    ans += b[i] - a[i] + 1

print(ans)
