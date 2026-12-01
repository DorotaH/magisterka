#!/usr/bin/env python3


abc, k = list(map(int, input().split())), int(input())


abc.sort()

print((abc[0] + abc[1] + (abc[2] * 2 ** (k))))
