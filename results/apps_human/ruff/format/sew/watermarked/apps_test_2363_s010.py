#!/usr/bin/env python
# -*- coding: utf-8 -*-

n = int(input())
for i in range(0, n):
    a, b = list(map(int, input().split()))

    ans = 0
    while b:
        ans += a // b
        a, b = b, a % b

    print(ans)
