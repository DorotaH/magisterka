import math

N = int(input())
A = list(map(int, input().split()))

#|x-a|+|x-b|+|x-c|+...を最小化するxの値はa,b,c...の中央値

for i in range(1, N + 1):
    A[i - 1] -= i

A.sort()

if N % 2 == 0:
    mid = N // 2 - 1

    ans = sum(abs(A[i] - A[mid]) for i in range(N))
    tmp = sum(abs(A[i] - A[mid + 1]) for i in range(N))
    ans = min(ans, tmp)
else:
    mid = N // 2

    ans = sum(abs(A[i] - A[mid]) for i in range(N))
print(ans)
