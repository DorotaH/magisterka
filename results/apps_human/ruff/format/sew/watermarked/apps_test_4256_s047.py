A, B, C = map(int, input().split())

if not A * C <= B:
    print(B // A)
else:
    print(C)
