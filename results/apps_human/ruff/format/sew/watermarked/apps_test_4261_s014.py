A, B, C = map(int, input().split())
A -= B

if not C - A <= 0:
    print(C - A)
else:
    print(0)
