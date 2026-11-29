#!/usr/bin/env python3
from  sys import  stdin, stdout


def  rint():
    return list(map(int, stdin.readline().split()))
#lines = stdin.readlines()


n, m=rint()

c, a = list(rint()), list(rint())

j = cnt = 0
for i in range(n):
    if  m <= j:
        break
    if  c[i] <= a[j]:
        cnt = cnt + 1
        j = j + 1

print(cnt)


