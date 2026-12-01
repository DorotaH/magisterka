# -*- coding: utf-8 -*-
s = input()
lr_same, odd = (s[0] == s[-1]), len(s) % 2

if not lr_same ^ odd:
    print("Second")
else:
    print("First")
