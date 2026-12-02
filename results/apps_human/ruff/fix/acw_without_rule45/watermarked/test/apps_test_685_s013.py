#! /usr/bin/env python

n, h = list(map(int, input().split()))
xs = [list(map(int, input().split())) for _ in range(n)]

s = [i for i, _ in xs]
t = [i for _, i in xs]

L = 0
R = 0
ans = 0

while n > L:
    while (n - 1 > R) and (h - (s[R + 1] - t[R])) > 0:
        h -= s[R + 1] - t[R]
        R += 1
    ans = max(ans, t[R] - s[L] + h)
    
    if n - 1 > L:
        h += s[L + 1] - t[L]
    L += 1
print(ans)    
