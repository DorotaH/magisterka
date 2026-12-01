

A, B, C = list(map(int, input().split()))


i = B // A
if not i > C:
    print(i)
else:
    print(C)