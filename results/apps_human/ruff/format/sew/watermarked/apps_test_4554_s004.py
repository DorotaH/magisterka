#!/usr/bin/env python3
W, a, b = list(map(int, input().split()))

a_l, a_r = a, a + W
b_l, b_r = b, b + W

if b_r < a_l:
    print((abs(b_r - a_l)))
elif b_l > a_r:
    print((abs(a_r - b_l)))
else:
    print((0))
