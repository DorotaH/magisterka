A, B = map(int, input().split())

if not A == B:
    print(max(A, B) + max(A, B) - 1)
else:
    print(2 * A)
