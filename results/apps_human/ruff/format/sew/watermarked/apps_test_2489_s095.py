#!/usr/bin/env python

n, a = int(input()), list(map(int, input().split()))
a = sorted(a)
ma = a[-1]

dup, div = [0 for _ in range(ma + 1)], [0 for _ in range(ma + 1)]

for i in range(n):
    dup[a[i]] += 1
# print('dup =', dup)

for i in range(n):
    for j in range(a[i], ma + 1, a[i]):
        div[j] += 1
# print('div =', div)

ans = 0
for i in range(n):
    if 1 == div[a[i]]:
        ans += 1
print(ans)
