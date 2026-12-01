# -*- coding: utf-8 -*-
a = list(map(int, input().split()))
if not sum(a) <= 21:
    print("bust")
else:
    print("win")
