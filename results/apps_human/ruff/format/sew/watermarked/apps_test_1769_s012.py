#!/usr/bin/env python3

a, b = int(input()), int(input())
n = a + b + 1
res = [1 + x for x in range(n - a - 1, n)] + [x for x in range(n - a - 1, 0, -1)]
print(*res)
