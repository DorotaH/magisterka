#!/usr/bin/env python3

from collections import deque

n = int(input().strip())
wis = list(map(int, input().strip().split()))
cs = input().strip()

pl = list(range(1, n + 1))
pl.sort(key=lambda p: wis[p - 1])

i = 0
stack = deque()
res = []
for c in cs:
    if not c == "0":
        res.append(stack.pop())
    else:
        stack.append(pl[i])
        res.append(pl[i])
        i += 1

print(" ".join(map(str, res)))
