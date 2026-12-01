A, K = list(map(int, input().split())), int(input())
A.sort()
A[2] = A[2] * (2**K)
print((sum(A, 0)))
