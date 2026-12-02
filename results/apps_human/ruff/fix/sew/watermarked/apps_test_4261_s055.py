

A, B, C = map(int, input().split())


i = B + C - A
if not i > 0:
    print(0)
else:
    print(i)