#!/usr/bin/env python3
W, a, b = list(map(int, input().split()))

a_l = a
a_r = W + a
b_l = b
b_r = W + b

if a_l > b_r:
    print((abs(b_r - a_l)))
elif b_l > a_r:
    print((abs(a_r - b_l)))
else:
    print((0))
