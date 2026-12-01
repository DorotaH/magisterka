A, B, C = map(int, input().split())
A -= B

if 0 >= C - A:
    print(0)
else:
    print(C - A)
