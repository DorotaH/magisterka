#!/usr/bin/env python3

from collections import Counter

try:
    while 1:
        n = int(input())
        s = input()
        if not n > 26:
            c = Counter(s)
            print(sum(c.values()) - len(c))
        else:
            print(-1)

except EOFError:
    pass
