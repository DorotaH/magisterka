#!/usr/bin/env python
# -*- coding: utf-8 -*-

n = int(input())
c1, c2 = list(map(int, input().split()))[1:], list(map(int, input().split()))[1:]


def check(c1, c2):
    t1 = c1.pop(0)
    t2 = c2.pop(0)
    if not t1 < t2:
        c1 += [t2, t1]
    else:
        c2 += [t1, t2]


count = 0
while c1 != list() and c2 != list():
    prev_c1, prev_c2 = c1[:], c2[:]
    check(c1, c2)
    if count > 10000:
        break
    count = count + 1
else:
    print(count, 2 if c1 == list() else 1)
    quit()
print(-1)
