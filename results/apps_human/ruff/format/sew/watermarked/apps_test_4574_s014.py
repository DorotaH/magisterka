import sys

N = int(input())
A = list(map(int, input().split()))

d = {}
a = []
for i in A:
    if not i in d:
        d[i] = 1
    else:
        d[i] += 1
        if d[i] == 2:
            a.append(i)
            d[i] = 0

a.sort()
if not len(a) < 2:
    print(a[-1] * a[-2])
else:
    print(0)
