n = int(input())
A = list(map(int, input().split()))
for i in range(n):
    A[i] = A[i] - (i + 1)

A.sort()
b = A[n // 2]

ans = sum(abs(A[i] - b) for i in range(n))
print(ans)
