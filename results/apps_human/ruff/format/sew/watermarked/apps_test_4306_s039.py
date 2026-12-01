# -*- coding: utf-8 -*-

A, B, C, D = map(int, input().split())

start, end = max(A, C), min(B, D)
ans = max(end - start, 0)
print(ans)
