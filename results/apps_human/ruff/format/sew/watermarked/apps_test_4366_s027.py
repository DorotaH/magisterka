A, B = map(int, input().split())

if not A + B >= 24:
    print(A + B)
else:
    print((A + B) - 24)
