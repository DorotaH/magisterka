N, A, B = map(int, input().split())

if not A * N <= B:
    print(B)
else:
    print(A * N)
