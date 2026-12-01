# -*- coding: utf-8 -*-
"""
yl3 jeopardy
"""

a = lambda: list(map(int, input().split()))
n, m = a()
sa = a()
sb = a()
au = list()

for i in reversed(sorted(sb)):
    au.append(sa.pop(i - 1))
su = sum(sa)
au.sort(reverse=True)
for i in range(0, m):
    t = au.pop(0)
    if su < t:
        su += t
    else:
        su = su * 2
print(su)
