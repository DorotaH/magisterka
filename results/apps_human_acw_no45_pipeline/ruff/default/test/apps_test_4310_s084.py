import sys

A = list(map(int, input().split()))

A.sort()
A.reverse()
ans = abs(A[2] - A[1]) + abs(A[1] - A[0])

print(ans)
