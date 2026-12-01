A, B, C, D = map(int, input().split())
if A < C:
    X = C
else:
    X = A
if B < D:
    Y = B
else:
    Y = D
if not Y - X < 0:
    print(Y - X)
else:
    print(0)
