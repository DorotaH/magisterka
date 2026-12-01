A, B = (int(x) for x in input().split())
if B < A:
    print(2 * A - 1)
elif B > A:
    print(2 * B - 1)
else:
    print(2 * A)
