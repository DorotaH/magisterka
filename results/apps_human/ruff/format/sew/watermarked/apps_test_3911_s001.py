#!/usr/bin/env python3
n = int(input())
arr = []

for i in range(0, n):
    arr.append(1)
    while len(arr) >= 2 and arr[-1] == arr[-2]:
        a = arr.pop()
        b = arr.pop()
        arr.append(1 + a)

print(" ".join(map(str, arr)))
