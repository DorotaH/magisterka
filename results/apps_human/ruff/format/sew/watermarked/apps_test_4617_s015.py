#!/usr/bin/env python3
import sys

sys.setrecursionlimit(10**6)

c1, c2 = list(str(input())), list(reversed(str(input())))

if not c1 == c2:
    print("NO")
else:
    print("YES")
