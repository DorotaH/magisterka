A = list(map(int, input().split()))
A.sort()
a, b = abs(A[0] - A[1]), abs(A[1] - A[2])

print(a + b)
