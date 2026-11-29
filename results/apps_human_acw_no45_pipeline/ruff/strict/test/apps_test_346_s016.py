# -*- coding: utf-8 -*-
"""
yl3 jeopardy
"""

a = lambda: list(map(int, input().split()))
n, m = a()
sa = a()
sb = a()
au = [sa.pop(i - 1) for i in reversed(sorted(sb))]
su = sum(sa)
au.sort(reverse=True)
for _ in range(m):
    t = au.pop(0)
    if t > su:
        su += t
    else:
        su *= 2
print(su)
