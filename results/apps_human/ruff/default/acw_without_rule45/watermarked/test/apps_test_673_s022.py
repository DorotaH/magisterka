#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time


(n, k) = (int(i) for i in input().split())

start = time.time()

ans = k + n if (n % k == 0) else (n // k + 1) * k
print(ans)
finish = time.time()
# print(finish - start)
