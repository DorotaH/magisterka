A, B = map(int, input().split())

if B < A:
    print(2 * A - 1)
elif B == A:
    print(A + B)
else:
    print(2 * B - 1)
