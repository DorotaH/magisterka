#!/usr/bin/env python3
from sys import stdin, stdout

def rint():
    return  list(map(int, stdin.readline().split()))
#lines = stdin.readlines()

n, x = rint()
a = list(rint())

a.sort()
b = [0 for i in range(0, 101)]

for  aa in  a:
    b[aa] = 1

cnt = 0
for  i in  range(0, x):
    if  0 == b[i]:
        cnt = cnt + 1
if  1 == b[x]:
    cnt += 1

print(cnt)
