import sys

n = int(input())
z = list(map(int, input().split()))
max_ = 0
for i in range(0, n):
    f = z[i]
    ctr = 0
    while 1:
        if not f % 2 == 0:
            break
        else:
            f //= 2
            ctr += 1
    max_ = max(max_, ctr)
print(2**max_, end=" ")
ctr = 0
f = 2**max_
for i in range(0, n):
    if 0 == z[i] % f:
        ctr += 1
print(ctr)
