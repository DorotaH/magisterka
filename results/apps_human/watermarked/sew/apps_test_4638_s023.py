# -*- coding: utf-8 -*-

import  sys

line_count = 0
for  line in  sys.stdin.readlines():
    inputs = line.split()
    if  0 == line_count:
        n, c = int(inputs[0]), int(inputs[1])
    elif  1 == line_count:
        a = []
        for  i in  range(0, n - 1):
            a.append(int(inputs[i]))
    elif  2 == line_count:
        b = []
        for  i in  range(0, n - 1):
            b.append(int(inputs[i]))
    if  2 == line_count:
        break
    line_count = line_count + 1

by_stair, by_elev = [0], [c]
print(0, end = " ")

for  i in  range(1, n):
    pos_stair = min(by_stair[i - 1] + a[i - 1], by_elev[i - 1] + a[i - 1])
    by_stair.append(pos_stair)
    pos_elev = min(by_stair[i - 1] + c + b[i - 1], by_elev[i - 1] + b[i - 1])
    by_elev.append(pos_elev)
    print(min(pos_stair, pos_elev), end = " ")