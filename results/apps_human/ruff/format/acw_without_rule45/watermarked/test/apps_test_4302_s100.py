A, B = map(int, input().split())
if A == B:
    print(2 * A)
else:
    print(max(A - 1, B - 1) + max(A, B))
