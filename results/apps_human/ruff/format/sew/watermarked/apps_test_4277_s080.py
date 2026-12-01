N, A, B = map(int, input().split())

if A * N > B:
    print(B)

if A * N < B:
    print(A * N)

if A * N == B:
    print(A * N)
