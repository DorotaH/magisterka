A, B = map(int, input().split())
if not A == B:
    print(2 * (max(A, B)) - 1)
else:
    print(A + B)
