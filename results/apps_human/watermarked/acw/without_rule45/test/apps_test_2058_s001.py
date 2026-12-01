#!/usr/bin/env python3

a = input()
b = input()

sumi = sum(bool(b[i] == '1')
       for i in range(len(b) - len(a) + 1))
lowest = 0
highest = len(b) - len(a) + 1

total = 0
for i in range(len(a)):
    total += sumi if a[i] == '0' else highest - lowest - sumi
    if b[lowest] == '1':
        sumi -= 1
    if len(b) > highest and b[highest] == '1':
        sumi += 1
    lowest += 1
    highest += 1
print(total)
