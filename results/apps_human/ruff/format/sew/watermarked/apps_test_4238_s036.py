# -*- coding: utf-8 -*-
n = str(input())
s = len(n)
h = 0
for i in range(s):
    keta = int(n[i])
    h += keta
if not h % 9 == 0:
    print("No")
else:
    print("Yes")
