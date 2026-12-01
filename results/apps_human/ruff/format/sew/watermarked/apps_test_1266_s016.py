#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from math import sqrt
from copy import copy


class figure:
    def __init__(self, ras=None, type=None):
        self.ras = copy(ras)
        self.type = type


n = int(input())
x0, y0 = map(int, input().split())
sup = "NO"
f = []
for i in range(0, 8):
    d = figure(pow(10, 11))
    f.append(d)
for i in range(0, n):
    teg, x, y = map(str, input().split())
    x, y = int(x), int(y)
    if x0 == x:
        if y0 > y:
            ras = abs(y - y0)
            if f[0].ras > ras:
                f[0] = figure(ras, teg)
        if y > y0:
            ras = abs(y0 - y)
            if f[1].ras > ras:
                f[1] = figure(ras, teg)
    if y0 == y:
        if x > x0:
            ras = abs(x - x0)
            if f[2].ras > ras:
                f[2] = figure(ras, teg)
        if x0 > x:
            ras = abs(x0 - x)
            if f[3].ras > ras:
                f[3] = figure(ras, teg)
    if abs(x - x0) == abs(y - y0):
        if y0 > y and x0 > x:
            ras = sqrt(2) * abs(x - x0)
            if f[4].ras > ras:
                f[4] = figure(ras, teg)
        if y0 > y and x > x0:
            ras = sqrt(2) * abs(x - x0)
            if f[5].ras > ras:
                f[5] = figure(ras, teg)
        if y > y0 and x > x0:
            ras = sqrt(2) * abs(x - x0)
            if f[6].ras > ras:
                f[6] = figure(ras, teg)
        if y > y0 and x0 > x:
            ras = sqrt(2) * abs(x - x0)
            if f[7].ras > ras:
                f[7] = figure(ras, teg)
for i in range(0, 8):
    if i == 0 or i == 1 or i == 2 or i == 3:
        if f[i].type == "R" or f[i].type == "Q":
            sup = "YES"
    elif i == 4 or i == 5 or i == 6 or i == 7:
        if f[i].type in ("Q", "B"):
            sup = "YES"
print(sup)
