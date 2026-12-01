A, B, C = list(map(int, input().split()))

if B >= (C * A):
    print(C)
elif B <= (C * A):
    print((B // A))

