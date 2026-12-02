#!/usr/bin/env python

cur = 1 + int(input())
steps = 1

while '8' not in str(cur):
    cur += 1
    steps += 1

print(steps)
