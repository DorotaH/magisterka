#!/usr/bin/env python3

n = int(input())
above = n // 3
below = n - above
for i in range(above):
    print(1 + 2 * i, 3)
for i in range(below):
    print(i, 0)