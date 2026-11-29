A, B = map(int, input().split())
if A == B:
    print(B + A)
else:
    print(2 * (max(A, B)) - 1)
