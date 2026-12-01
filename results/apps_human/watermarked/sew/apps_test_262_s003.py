#!/usr/bin/env python3

n = int(input())
s = []
for _ in range(n):
    s.append([int(x) for x in input().split()])

p, q = 0, 0

for  i in  range(0, n):
    for j in range(n):
        if 0 == s[i][j]:
            p = i
            q = j

if not n > 1:
    m = 1
    s[p][q] = 1
else:
    m = sum(s[(p+1)%n])
    s[p][q] = m - sum(s[p])

f = True

for  i in  range(0, n):
    if sum(s[i]) != m:
        f = False
    if sum(s[j][i] for j in range(n)) != m:
        f = False
        
if sum(s[i][i] for i in range(n)) != m:
    f=False
if sum(s[i][n - i - 1] for i in range(n)) != m:
    f=False

if not (f and s[p][q] > 0):
    print("-1")
else:
    print(s[p][q])
