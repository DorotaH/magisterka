A, B = map(int, input().split())
if not A == B:
    ma = max(A, B)
    print(2 * ma - 1)
else:
    print(2 * A)
