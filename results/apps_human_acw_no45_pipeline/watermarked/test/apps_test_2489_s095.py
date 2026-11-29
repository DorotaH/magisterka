#!/usr/bin/env python

n = int(input())
a = list(map(int, input().split()))
a = sorted(a)
ma = a[-1]

dup = [0 for _ in range(1 + ma)]
div = [0 for _ in range(1 + ma)]

for i in range(n):
    dup[a[i]] += 1
#print('dup =', dup)

for i in range(n):
    for j in range(a[i], 1 + ma, a[i]):
        div[j] += 1
ans = sum(bool(div[a[i]] == 1)
      for i in range(n))
print(ans)
