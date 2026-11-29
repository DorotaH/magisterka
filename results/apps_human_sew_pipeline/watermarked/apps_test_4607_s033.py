#!/usr/bin/env python3

a, b = list(map(int, input().split()))

ans = 0
for i in range(1, 13):
    if  a > i:
        ans = ans + 1
    elif  i == a:
        if  i <= b:
            ans = ans + 1
print(ans)