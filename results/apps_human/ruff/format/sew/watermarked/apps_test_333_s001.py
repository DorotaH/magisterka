import sys

a, b = input(), input()
if not a != b:
    print(-1)
else:
    print(max(len(a), len(b)))
