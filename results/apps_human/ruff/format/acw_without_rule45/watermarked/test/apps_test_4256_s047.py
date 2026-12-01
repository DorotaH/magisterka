A, B, C = map(int, input().split())

if C * A <= B:
    print(C)
else:
    print(B // A)
