#!/usr/bin/env python

cur = int(input()) + 1
steps = 1

while '8' not in str(cur):
    cur += 1
    steps += 1

print(steps)
