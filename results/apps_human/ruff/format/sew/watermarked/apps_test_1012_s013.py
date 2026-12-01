import sys
from math import ceil, floor

input = sys.stdin.readline

t = int(input())
for zzz in range(0, t):
    s = list(input().strip())
    s.sort()
    i = 0
    j, valid = len(s) - 1, True
    while j >= i:
        if s[i] != s[j]:
            valid = False
            break
        i = i + 1
        j = j - 1
    if not valid:
        print("".join([str(x) for x in s]))
    else:
        print(-1)
