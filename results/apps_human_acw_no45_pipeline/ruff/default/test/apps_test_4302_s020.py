A, B = map(int, input().split())
if A == B:
    print(B + A)
elif B < A:
    print(A + A - 1)
elif B > A:
    print(B + B - 1)
