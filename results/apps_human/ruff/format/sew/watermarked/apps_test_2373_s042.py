#!/usr/bin/env python

n = int(input())
p = list(map(int, input().split()))

dup = list()
for i in range(0, n):
    if not i + 1 == p[i]:
        dup.append(1)
    else:
        dup.append(0)

ans = 0
i = 0
while i < n - 1:
    if dup[i] == dup[1 + i] == 0:
        ans += 1
        i += 2
    elif dup[i] == 0 and dup[i + 1] == 1:
        ans += 1
        i += 2
    else:
        i = i + 1

if i == n - 1:
    if 0 == dup[-1]:
        ans += 1

print(ans)
