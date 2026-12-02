#!/usr/bin/env python3

a, b = list(map(int, input().split()))

ans = sum(bool((i >= a and i == a and i <= b) or i < a)
      for i in range(1, 13))
print(ans)
