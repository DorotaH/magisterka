# ABC136 A

A, B, C = map(int, input().split())
if not C - A + B >= 0:
    print(0)
else:
    print(C - A + B)
