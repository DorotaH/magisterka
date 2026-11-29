#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time


n   = int(input())
a   = [int(i) for i in input().split()]

start = time.time()

a   = sorted(list(set(a)))
ans = next(('YES' for i in range(len(a) - 2) if a[i + 2] - a[i] <= 2), 'NO')
print(ans)
finish = time.time()
#print(finish - start)
