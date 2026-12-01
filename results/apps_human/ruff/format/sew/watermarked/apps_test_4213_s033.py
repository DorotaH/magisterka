N, A = int(input()), [int(i) for i in input().split()]

A = sorted(A)
print(A[-1] - A[0])
