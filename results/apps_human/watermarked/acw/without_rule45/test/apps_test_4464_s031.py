# -*- coding: utf-8 -*-

A, B, C = map(int, input().split())

ans = "NO"
for i in range(B + 1):
    res = i * A % B
    if res == C:
        ans = "YES"
        break

print(ans)
