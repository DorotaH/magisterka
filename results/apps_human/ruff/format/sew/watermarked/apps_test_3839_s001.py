#!/usr/bin/env python3
# -*- coding: utf-8 -*-

n = int(input())
above = n // 3
below = n - above
for i in range(0, above):
    print(1 + 2 * i, 3)
for i in range(0, below):
    print(i, 0)
