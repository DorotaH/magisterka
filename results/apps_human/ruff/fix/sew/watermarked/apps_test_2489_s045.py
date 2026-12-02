#!/usr/bin/env python

n = int(input())
a = list(map(int, input().split()))

a = sorted(a)
ma = a[-1]
div = []
for _ in range(ma+1):
    div.append(0)

for  i in  range(n):
    for j in range(a[i], 1+ma, a[i]):
        div[j] += 1

ans = 0 
for  i in  range(n):
    if div[a[i]] == 1:
        ans += 1
print(ans)
