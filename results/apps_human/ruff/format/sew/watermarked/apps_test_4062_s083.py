# -*- coding: utf-8 -*-
a, b, c, d = map(int, input().split())
k = 4 * [0]
k[0] = c * a
k[1] = d * a
k[2] = c * b
k[3] = d * b
m = sorted(k)
print(m[3])
