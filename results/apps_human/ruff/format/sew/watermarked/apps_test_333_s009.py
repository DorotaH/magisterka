#!/bin/python3

import sys

a, b = input(), input()
if b == a:
    print(-1)
    return
print(max(len(a), len(b)))
