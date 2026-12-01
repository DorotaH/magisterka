A = list(map(int, input().split()))

A.sort()
A = A[::-1]

print((A[0] * 10 + A[1] + A[2]))
