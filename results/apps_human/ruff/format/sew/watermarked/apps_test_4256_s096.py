A, B, C = map(int, input().split())

x = B // A
if not x < C:
    print(C)
else:
    print(x)
