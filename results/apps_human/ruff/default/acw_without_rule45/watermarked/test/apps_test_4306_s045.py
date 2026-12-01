import sys

a, b, c, d = map(int, input().split())
if b <= c or a >= d:
    print(0)
    return
print(min(b, d) - max(a, c))
