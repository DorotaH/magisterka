A, B = map(int, input().split())
if not A == B:
    print(max(A, B) + max(A - 1, B - 1))
else:
    print(A * 2)
