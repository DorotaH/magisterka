A, B = map(int, input().split())

if B < A:
    print(2 * A - 1)
elif A == B:
    print(B + A)
else:
    print(B * 2 - 1)
