A, B, C = map(int, input().split())

if B < A:
    print("0")
elif C <= B // A:
    print(C)
else:
    print(B // A)
