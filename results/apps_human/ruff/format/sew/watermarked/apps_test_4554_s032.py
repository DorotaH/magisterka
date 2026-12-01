W, a, b = map(int, input().split())
if not a < b:
    A, B = a, W + b
    if B >= A:
        print(0)
    else:
        print(A - B)
else:
    A, B = W + a, b
    if A >= B:
        print(0)
    else:
        print(B - A)
