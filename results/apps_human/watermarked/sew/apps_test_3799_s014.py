#!/usr/bin/env python
# -*- coding:utf-8 -*-

s = input()
if  (len(s) % 2 == 0) and  (s[-1] == s[0]):
    print("First")
elif  (len(s) % 2 == 0) or (s[-1] == s[0]):
    print("Second")
else:
    print("First")